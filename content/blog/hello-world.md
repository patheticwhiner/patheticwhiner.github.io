---
title: "建站记录：用 Hugo + Hextra 搭建个人主页与知识库"
date: 2026-12-14T22:00:00+08:00
authors:
  - name: 胡子瀚
    link: https://github.com/patheticwhiner
tags:
  - Hugo
  - 博客
math: true
---

站点正式上线。这里汇总个人主页、技术博客与长期维护的知识库，主要记录 **嵌入式 Linux**、**音视频系统**、**C++ / FreeRTOS** 以及 **主动噪声控制（ANC）与信号处理** 方向的实践笔记。

<!--more-->

## 为什么选择 Hugo + Hextra

- **纯 Markdown 写作**：内容与框架解耦，本地任意编辑器可写，版本管理清晰。
- **博客与知识库一体**：零散排障和阶段总结放进 `/blog`，系统梳理的文档目录放进 `/docs`，全站自带客户端全文检索。
- **开箱支持公式与代码高亮**：在 Front Matter 开启 `math: true` 后，可以直接书写行内与行间 LaTeX 公式。

例如，标准 FxLMS 算法的滤波器权值更新公式可以写为：

$$
\mathbf{w}(n+1) = \mathbf{w}(n) + \mu \, e(n) \, \mathbf{x}'(n), \qquad \mathbf{x}'(n) = \hat{s}(n) * \mathbf{x}(n)
$$

其中 $e(n)$ 为误差麦克风采样，$\hat{s}(n)$ 为辨识得到的次级声路冲激响应。

## 后续更新计划

1. 整理 ARM Linux 媒体服务、GStreamer 管线与 `libusb` 采集链路的工程排障记录。
2. 补充 FreeRTOS 调度机制、`heap_4` 内存管理与 C++ 资源生命周期笔记。
3. 沉淀主动噪声控制（FxLMS / MIMO ANC / 因果 DeepANC）与声学测试实验方法。
