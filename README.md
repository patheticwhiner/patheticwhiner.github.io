# 胡子瀚 · Blog

**网站地址：** <https://patheticwhiner.github.io>

> 基于 [Hugo](https://gohugo.io/) 与 [Hextra](https://imfing.github.io/hextra) 主题搭建的个人博客与笔记空间（Git Submodule 方式引入，本地无需安装 Go）。  
> 推送到 `main` 分支后，GitHub Actions 会自动构建并部署到 GitHub Pages。

## 目录结构

```text
content/
├── _index.md         # 首页（个人简介 + 文章列表 + 四个板块入口 + 公众号/Notion 联动）
├── blog/             # 博客文章（首页按时间自动展示最新文章）
├── docs/             # 知识库（嵌入式 Linux / 声学与 ANC / C++ 与 RTOS）
├── culture/index.md  # 乐与读（微信公众号「摇滚乐迷不会吉他」、唱片与书影音）
├── misc/index.md     # 杂集（Notion 空间、友情链接与网站日志）
└── about/index.md    # 关于我（侧边名片、教育与实习时间线、项目记录）
data/
├── wechat.yaml       # 微信公众号名称、简介、二维码路径与收录推送配置
└── notion.yaml       # Notion 公开空间入口卡片配置
scripts/
└── sync_notion.py    # 可选：将 Notion Database 文章同步为 Hugo Markdown
static/
├── images/           # 头像、项目配图与公众号二维码（wechat-qr.png）
└── videos/           # 项目演示视频（可选）
```

## 本地预览

```bash
git submodule update --init --recursive
hugo server --buildDrafts --disableFastRender
```

打开 <http://localhost:1313> 即可实时预览。

## 新建内容

```bash
# 新建博客文章（自动出现在首页「文章」列表）
hugo new content/blog/<文章名>.md

# 新建知识库文档
hugo new content/docs/<目录>/<文章名>.md
```

若文章包含数学公式，在 Front Matter 中添加 `math: true` 即可自动渲染 KaTeX。

## 关联微信公众号与 Notion

1. **微信公众号（摇滚乐迷不会吉他）**：
   - 配置文件在 `data/wechat.yaml`。
   - 可将公众号二维码保存到 `static/images/wechat-qr.png` 并在 `data/wechat.yaml` 中设置 `qr_image: "/images/wechat-qr.png"`，首页与「乐与读」页会自动展示二维码；也可在 `featured_articles` 中收录精选推送链接。
2. **Notion 空间与自动同步**：
   - 公开入口：编辑 `data/notion.yaml` 填入公开分享链接（`*.notion.site`），首页与「杂集」会自动变为直达跳转卡片。
   - 自动同步文章：在 GitHub 仓库 **Settings → Secrets and variables → Actions** 配置 `NOTION_TOKEN` 与 `NOTION_DATABASE_ID`，部署时会自动把 `Status = Published` 的页面转为 Markdown 写入 `content/blog/notion/`。

## 部署到 GitHub Pages

1. 在 GitHub（`patheticwhiner` 账号下）创建公开仓库 `patheticwhiner.github.io`。
2. 首次提交并推送：

   ```bash
   git add .
   git commit -m "init personal blog"
   git remote add origin https://github.com/patheticwhiner/patheticwhiner.github.io.git
   git push -u origin main
   ```

3. 在仓库 **Settings → Pages → Build and deployment** 将 **Source** 设为 **GitHub Actions** 即可上线。
