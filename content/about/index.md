---
title: 关于
toc: false
profile:
  name: 胡子瀚
  english_name: Zihan Hu
  avatar: /images/avatar.svg
  tagline: 嵌入式 Linux · 音视频与主动噪声控制
  location: 广东 · 深圳
  affiliation: 哈尔滨工业大学（深圳）
  email: schizoreptile@foxmail.com
  wechat: 摇滚乐迷不会吉他
  github: https://github.com/patheticwhiner
  skills:
    - C / C++
    - Embedded Linux
    - GStreamer
    - V4L2 / ALSA
    - libusb / IPC
    - FreeRTOS
    - STM32 / FPGA
    - Python / PyTorch
    - MATLAB / Simulink
    - ANC / DSP
    - Git / Buildroot
---

{{< about-layout >}}
{{< about-section title="关于我" icon="user" >}}

你好，我是胡子瀚，目前在哈尔滨工业大学（深圳）攻读电子信息硕士学位（控制科学与工程方向）。

平时主要在做 **嵌入式 Linux 多媒体与设备通信**、**实时系统** 以及 **主动噪声控制（ANC）与音频信号处理** 相关的工作与课题，希望把学到的东西一步步落到真实的板端和实验链路上。工作和学习之外，喜欢听摇滚、看书，业余在微信公众号 **「摇滚乐迷不会吉他」** 写点随笔。

{{< /about-section >}}
{{< about-section title="教育背景与荣誉" icon="graduation" kind="timeline" >}}

- **哈尔滨工业大学（深圳）· 电子信息 硕士**（2024.09 – 2027.03，前 24.6%）  
  硕士研究生学业二等奖学金（2024–2026）
- **哈尔滨工业大学（深圳）· 自动化 本科**（2020.09 – 2024.06，前 11.4%）  
  本科生学业奖学金（2020–2023）、校级“优秀学生奖”

{{< /about-section >}}
{{< about-section title="实习经历" icon="briefcase" kind="timeline" >}}

- **影石创新科技（Insta360）· 嵌入式软件开发实习生**（2026.03 – 2026.07）  
  参与全景相机 Linux 用户态媒体服务开发与联调：处理姿态变化与管线重建并发引起的状态竞态与显示尺寸错配问题；定位并修复取消预录场景下的 UAF 崩溃；基于 C++/IBus 维护多模式配置映射；在 QCS8625 平台开展硬件与软件 AAC 编码器对照评测。

{{< /about-section >}}
{{< about-section title="项目与研究" icon="project" kind="projects" >}}

{{< media-cards >}}
  {{< media-card title="ARM Linux 多媒体采集与录制服务" tag="Embedded Linux" image="/images/proj/arm-linux-media.svg" >}}
基于 i.MX6ULL / Buildroot 将媒体引擎重构为独立 `mediad` 后台服务，通过本地 Socket 为 Qt 界面与 `mediactl` 提供统一接口；基于 C++/libusb 接入非 UAC 八通道 USB-DAQ 并经 GStreamer `appsrc` 编排录制与预览链路。
  {{< /media-card >}}
  {{< media-card title="2026 CCF 主动降噪赛题｜轻量因果 DeepANC" tag="DeepANC" image="/images/proj/deepanc.svg" >}}
面向在线 ANC 因果约束，融合多分辨率频域特征、GRU 与稳定对角 SSM，块级生成 1024-tap 动态控制 FIR。模型约 11.4 万参数、145.3 MFLOPs，本地统一协议评测 seen/unseen proxy 为 6.560 / 5.122 dB，RTF 0.347。
  {{< /media-card >}}
  {{< media-card title="STM32 + FPGA 电机主动降噪系统" tag="DSP / FPGA" image="/images/proj/stm32-fpga-anc.svg" >}}
面向 BLDC 200–800 Hz 阶次噪声，以 STM32/FreeRTOS 组织电机控制与采集、FPGA 执行定点 FxLMS；通过 2.4 Mbps UART+DMA 传输 Q3.21/Q1.23 参数与采样数据，并编写 C++17/ImGui/ImPlot 上位机与 MATLAB 分析脚本。
  {{< /media-card >}}
  {{< media-card title="多通道汽车道路噪声主动控制" tag="MIMO ANC" image="/images/proj/mimo-road-anc.svg" >}}
声华杯赛题二：解析 18 通道 PCM，建立 6 扬声器至 6 麦克风的 36 条 128-tap 次级声路；实现因果 FxNLMS、Wiener 与 BCD-Newton 对照原型，在 30–350 Hz A 计权六类路况留一验证下 256-tap 共享控制器折均值 7.363 dB。
  {{< /media-card >}}
  {{< media-card title="自适应输出调节窄带主动噪声控制" tag="硕士课题" image="/images/proj/narrowband-aor.svg" >}}
针对旋转机械低频窄带噪声开展声学管道辨识与仿真建模；在输出调节框架下设计基于内模原理的自适应观测器以跟踪未知时变频率，并结合 SFANC/1D-CNN 探索宽带时变场景。
  {{< /media-card >}}
  {{< media-card title="ROS / FreeRTOS 异构巡检机器人" tag="RTOS" image="/images/proj/ros-freertos.svg" >}}
在实验室 ROS/STM32 巡检平台上开展 FreeRTOS 内核实验性扩展：设计阶段感知的优先级调度接口，并针对 `heap_4` 实现延迟内存合并机制，在 POSIX 环境下构建碎片化压力与观测测试。
  {{< /media-card >}}
{{< /media-cards >}}

{{< /about-section >}}
{{< /about-layout >}}
