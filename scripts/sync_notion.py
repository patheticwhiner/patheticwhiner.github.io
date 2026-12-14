#!/usr/bin/env python3
"""Sync published pages from a Notion Database into Hugo Markdown files.

Required environment variables:
  NOTION_TOKEN        Notion Internal Integration Secret (ntn_... / secret_...)
  NOTION_DATABASE_ID  Target Notion Database ID

Optional environment variables:
  NOTION_OUTPUT_DIR   Relative output directory under repo root (default: content/blog/notion)
  NOTION_STATUS_PROP  Status/Select property name used for publishing filter (default: Status)
  NOTION_STATUS_VALUE Published status value to include (default: Published; set empty to sync all)
"""

import json
import os
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

NOTION_VERSION = "2022-06-28"
REPO_ROOT = Path(__file__).resolve().parent.parent


def notion_request(method: str, path: str, token: str, body: dict | None = None) -> dict:
    url = f"https://api.notion.com/v1{path}"
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
            "User-Agent": "hugo-notion-sync",
        },
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return json.loads(resp.read().decode("utf-8"))


def rich_text_to_md(items: list[dict]) -> str:
    parts = []
    for item in items or []:
        t = item.get("type")
        if t == "equation":
            expr = item.get("equation", {}).get("expression", "")
            parts.append(f"${expr}$")
            continue
        text = item.get("plain_text", "")
        if not text:
            continue
        ann = item.get("annotations", {})
        if ann.get("code"):
            text = f"`{text}`"
        if ann.get("bold"):
            text = f"**{text}**"
        if ann.get("italic"):
            text = f"*{text}*"
        if ann.get("strikethrough"):
            text = f"~~{text}~~"
        href = item.get("href")
        if href:
            text = f"[{text}]({href})"
        parts.append(text)
    return "".join(parts)


def extract_title(props: dict) -> str:
    for prop in props.values():
        if prop.get("type") == "title":
            return "".join(x.get("plain_text", "") for x in prop.get("title", [])).strip() or "Untitled"
    return "Untitled"


def extract_tags(props: dict) -> list[str]:
    for key in ("Tags", "tags", "标签"):
        prop = props.get(key)
        if prop and prop.get("type") == "multi_select":
            return [x["name"] for x in prop.get("multi_select", []) if x.get("name")]
    return ["Notion"]


def extract_date(page: dict) -> str:
    props = page.get("properties", {})
    for key in ("Date", "date", "日期", "PublishedAt"):
        prop = props.get(key)
        if prop and prop.get("type") == "date" and prop.get("date"):
            start = prop["date"].get("start")
            if start:
                return start
    return page.get("created_time", "")[:10]


def extract_slug(page: dict, title: str) -> str:
    props = page.get("properties", {})
    for key in ("Slug", "slug"):
        prop = props.get(key)
        if prop and prop.get("type") == "rich_text":
            val = "".join(x.get("plain_text", "") for x in prop.get("rich_text", [])).strip()
            if val:
                return re.sub(r"[^a-zA-Z0-9_-]+", "-", val).strip("-").lower()
    ascii_slug = re.sub(r"[^a-zA-Z0-9]+", "-", title).strip("-").lower()
    short_id = page.get("id", "").replace("-", "")[:8]
    return f"{ascii_slug}-{short_id}" if ascii_slug else f"notion-{short_id}"


def fetch_blocks(block_id: str, token: str) -> list[dict]:
    blocks = []
    cursor = None
    while True:
        qs = f"?page_size=100{f'&start_cursor={cursor}' if cursor else ''}"
        res = notion_request("GET", f"/blocks/{block_id}/children{qs}", token)
        blocks.extend(res.get("results", []))
        if not res.get("has_more"):
            break
        cursor = res.get("next_cursor")
    return blocks


def blocks_to_md(blocks: list[dict], token: str, indent: int = 0) -> tuple[str, bool]:
    lines = []
    has_math = False
    prefix = "  " * indent

    for b in blocks:
        btype = b.get("type", "")
        data = b.get(btype, {})
        rt = rich_text_to_md(data.get("rich_text", []))
        if "$" in rt:
            has_math = True

        if btype == "paragraph":
            lines.append(f"{prefix}{rt}" if rt else "")
            lines.append("")
        elif btype in ("heading_1", "heading_2", "heading_3"):
            level = int(btype[-1])
            lines.append(f"{'#' * level} {rt}")
            lines.append("")
        elif btype == "bulleted_list_item":
            lines.append(f"{prefix}- {rt}")
        elif btype == "numbered_list_item":
            lines.append(f"{prefix}1. {rt}")
        elif btype == "to_do":
            mark = "x" if data.get("checked") else " "
            lines.append(f"{prefix}- [{mark}] {rt}")
        elif btype == "quote":
            lines.append(f"{prefix}> {rt}")
            lines.append("")
        elif btype == "callout":
            lines.append(f"{prefix}> [!NOTE]")
            lines.append(f"{prefix}> {rt}")
            lines.append("")
        elif btype == "code":
            lang = data.get("language", "")
            code_text = "".join(x.get("plain_text", "") for x in data.get("rich_text", []))
            lines.append(f"```{lang}")
            lines.append(code_text)
            lines.append("```")
            lines.append("")
        elif btype == "equation":
            has_math = True
            expr = data.get("expression", "")
            lines.append("$$")
            lines.append(expr)
            lines.append("$$")
            lines.append("")
        elif btype == "divider":
            lines.append("---")
            lines.append("")
        elif btype == "image":
            img_type = data.get("type")
            url = data.get(img_type, {}).get("url", "")
            caption = rich_text_to_md(data.get("caption", []))
            if url:
                lines.append(f"![{caption}]({url})")
                lines.append("")

        if b.get("has_children"):
            child_md, child_math = blocks_to_md(fetch_blocks(b["id"], token), token, indent + 1)
            has_math = has_math or child_math
            if child_md.strip():
                lines.append(child_md.rstrip())

    return "\n".join(lines).strip() + "\n", has_math


def query_database(db_id: str, token: str, status_prop: str, status_val: str) -> list[dict]:
    pages = []
    cursor = None
    while True:
        body: dict = {"page_size": 100}
        if cursor:
            body["start_cursor"] = cursor
        if status_prop and status_val:
            body["filter"] = {
                "or": [
                    {"property": status_prop, "status": {"equals": status_val}},
                    {"property": status_prop, "select": {"equals": status_val}},
                ]
            }
        try:
            res = notion_request("POST", f"/databases/{db_id}/query", token, body)
        except urllib.error.HTTPError:
            # Retry without filter if database doesn't define Status/Select matching schema.
            body.pop("filter", None)
            res = notion_request("POST", f"/databases/{db_id}/query", token, body)
        pages.extend(res.get("results", []))
        if not res.get("has_more"):
            break
        cursor = res.get("next_cursor")
    return pages


def yaml_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace('"', '\\"')


def main() -> int:
    token = os.environ.get("NOTION_TOKEN", "").strip()
    db_id = os.environ.get("NOTION_DATABASE_ID", "").strip()
    if not token or not db_id:
        print(
            "[sync_notion] NOTION_TOKEN or NOTION_DATABASE_ID not set; skipping sync.",
            file=sys.stderr,
        )
        return 0

    out_dir = REPO_ROOT / os.environ.get("NOTION_OUTPUT_DIR", "content/blog/notion")
    status_prop = os.environ.get("NOTION_STATUS_PROP", "Status").strip()
    status_val = os.environ.get("NOTION_STATUS_VALUE", "Published").strip()

    out_dir.mkdir(parents=True, exist_ok=True)
    pages = query_database(db_id, token, status_prop, status_val)
    print(f"[sync_notion] Found {len(pages)} pages from Notion database.")

    for page in pages:
        props = page.get("properties", {})
        title = extract_title(props)
        date = extract_date(page)
        tags = extract_tags(props)
        slug = extract_slug(page, title)
        body_md, has_math = blocks_to_md(fetch_blocks(page["id"], token), token)

        tags_yaml = "\n".join(f"  - \"{yaml_escape(t)}\"" for t in tags)
        front_matter = (
            "---\n"
            f"title: \"{yaml_escape(title)}\"\n"
            f"date: {date}\n"
            "tags:\n"
            f"{tags_yaml}\n"
            f"math: {'true' if has_math else 'false'}\n"
            f"notion_id: \"{page['id']}\"\n"
            "---\n\n"
        )
        target = out_dir / f"{slug}.md"
        target.write_text(front_matter + body_md, encoding="utf-8")
        print(f"[sync_notion] Synced -> {target.relative_to(REPO_ROOT)}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
