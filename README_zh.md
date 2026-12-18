<div align="center">

# Robots Studio

### 面向宇树机器人集群的自主空间探索、L0–L6 三维语义记忆与去遥控全人机交互具身大脑操作系统

[![交互范式](https://img.shields.io/badge/交互范式-去遥控%20全人机交互-0f172a?style=flat-square)](#1-去遥控全人机交互范式)
[![空间记忆](https://img.shields.io/badge/空间记忆-L0--L6%20三维语义世界模型-1d4ed8?style=flat-square)](#2-自主空间探索与-l0l6-分层三维语义记忆)
[![技能总线](https://img.shields.io/badge/Studio%20技能总线-32%20项能力%20%C2%B7%2015%20大面板-047857?style=flat-square)](#3-studio-全量模块化能力矩阵32-项)
[![开放校验工具](https://img.shields.io/badge/开放工具-validate__semantic__map.py（18_单测）-0284c7?style=flat-square)](#1-秒运行开放标准校验与交互式可视化工具零依赖)
[![3D沙盒](https://img.shields.io/badge/3D空间沙盒-免登录直连-0d9488?style=flat-square)](https://www.lllrobots.com/studio-demo/)
[![8场景动作沙盒](https://img.shields.io/badge/8场景动作沙盒-免登录直连-0284c7?style=flat-square)](https://www.lllrobots.com/motion-demo/)
[![协议](https://img.shields.io/badge/文档与接口规范-Apache--2.0-475569?style=flat-square)](./LICENSE)

**[1 秒快速验证](#1-秒运行开放标准校验与交互式可视化工具零依赖)** ·
**[操作过程动图](#操作过程高清动图实录)** ·
**[在线 3D 空间沙盒](https://www.lllrobots.com/studio-demo/)** ·
**[8 场景动作沙盒](https://www.lllrobots.com/motion-demo/)** ·
**[系统架构](#系统架构)** ·
**[L0–L6 记忆](#2-自主空间探索与-l0l6-分层三维语义记忆)** ·
**[32 项能力矩阵](#3-studio-全量模块化能力矩阵32-项)** ·
**[公开规范](#5-公开接口规范与配套开源工具)** ·
**[English README](./README.md)** ·
**[整机报价与出口咨询](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio)**

</div>

> **⚡ 1 行命令 30 秒跑通（零第三方依赖）**：`git clone https://github.com/guma-robots/guma-robots-studio.git && cd guma-robots-studio && python3 tools/validate_semantic_map.py examples/sample_showroom_l0_l6.json --export-html map.html`  
> **⭐ 点击右上角 Star 收藏**追踪 `L0–L6` 语义地图与 32 技能总线更新 · **💬 [具身大脑问答](https://github.com/guma-robots/guma-robots-studio/discussions)** · **📦 [整机/集群商务报价](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio)** · **🔍 [48 项二手验机指南](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio)**

---


<!-- R51_ENTERPRISE_DEV_DELIVERY:START -->
> ### Enterprise Delivery: Showroom Navigation & Tour Guide Development (Unitree Full Lineup)
> Production custom development for corporate showrooms, science museums, and overseas delegations in Shanghai: multi-floor 3D semantic mapping, autonomous obstacle avoidance, voice Q&A HRI, and live showroom handover (`G1 / R1 / Go2 / B2`; `H1-2 / H2 / H2-X` restricted to research/static display; `custom_quote_only`).
> - **Engineering & Showroom Links**: [Showroom Navigation Solution (EN)](https://www.lllrobots.com/en/studio.html?utm_source=github&utm_medium=dev_card_r51&utm_campaign=guma-robots-studio) · [3D Studio Sandbox (No Login)](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=dev_card_r51&utm_campaign=guma-robots-studio) · [Book Shanghai Showroom Live Demo (Overseas & Local)](https://www.lllrobots.com/en/shanghai-showroom.html?utm_source=github&utm_medium=dev_card_r51&utm_campaign=guma-robots-studio) · [Custom Dev Quote](https://www.lllrobots.com/en/contact.html?utm_source=github&utm_medium=dev_card_r51&utm_campaign=guma-robots-studio)
> - **Direct Engineering Contact**: Hotline `400-160-6010` · Email `hi@lllrobots.com` · WhatsApp `+86 199 0379 9558` · Pre-Owned 48-Pt Desk `hello@info.robotandpet.com` (`400-110-1606`)
>
> ### 企业级开发交付：宇树全品类展厅自主导航与导览系统定制
> 承接企业展厅、科技馆、品牌中心及海外来沪科技考察团实地接待：多层 3D 语义建图、动态避障导览、语音讲解交互与现场交付（`G1 / R1 / Go2 / B2` 实景交付；`H1-2 / H2 / H2-X` 仅用于科研验证与静态展陈；按项目需求书面报价）。
> - **开发对接与上海展厅入口**: [展厅自主导航与导览开发方案 (ZH)](https://www.lllrobots.com/studio.html?utm_source=github&utm_medium=dev_card_r51_zh&utm_campaign=guma-robots-studio) · [3D Studio 免登录沙箱](https://www.lllrobots.com/studio-demo/?utm_source=github&utm_medium=dev_card_r51_zh&utm_campaign=guma-robots-studio) · [预约上海真机展厅实地看机 / 海外科技研学接待](https://www.lllrobots.com/shanghai-showroom.html?utm_source=github&utm_medium=dev_card_r51_zh&utm_campaign=guma-robots-studio) · [获取开发定制报价](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=dev_card_r51_zh&utm_campaign=guma-robots-studio)
> - **官方商务与技术支持**：上海鼓马机器人 `400-160-6010` / `hi@lllrobots.com` · WhatsApp `+86 199 0379 9558` · 机复宝二手验机 `400-110-1606`
<!-- R51_ENTERPRISE_DEV_DELIVERY:END -->
## 操作过程高清动图实录

无需登录即可在 **[在线 3D 虚拟空间沙盒 (`https://www.lllrobots.com/studio-demo/`)](https://www.lllrobots.com/studio-demo/)**（3 台骨骼驱动 `G1` + 第一视角实拍监控）亲自试用空间建图与多机控制，或进入 **[8 场景 50 Hz 动作预演沙盒 (`https://www.lllrobots.com/motion-demo/`)](https://www.lllrobots.com/motion-demo/)** 交互体验多机编排（产品详页见 [`https://www.lllrobots.com/studio.html`](https://www.lllrobots.com/studio.html)）。

<table>
  <tr>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_01_9layer_semantic_map.webp" alt="9 层语义建图与虚拟禁区安全围栏" width="100%" /><br />
      <strong>1. 9 层语义建图与虚拟禁区安全围栏</strong><br />
      <sub>L0–L6 分层三维点云、5 类虚拟电子围栏与语义展位锚点</sub>
    </td>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_02_cad_prior_localization.webp" alt="3.4 mm CAD 先验图纸解析与精定位" width="100%" /><br />
      <strong>2. 3.4 mm CAD 先验图纸解析与精定位</strong><br />
      <sub>激光点云与建筑 CAD/PDF 平面图先验配准及断电重启自动重定位</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_03_task_timeline_dispatch.webp" alt="拖拽式航点路径与多机任务流编排" width="100%" /><br />
      <strong>3. 拖拽式航点路径与多机任务流编排</strong><br />
      <sub>多机走廊自动错峰调度、巡检/导览任务流与低电量自动回充</sub>
    </td>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_04_dexhand_6joint_control.webp" alt="6 关节灵巧手实时滑块仿真与真机驱动" width="100%" /><br />
      <strong>4. 6 关节灵巧手实时仿真与真机驱动</strong><br />
      <sub>支持 <code>Dex3-1</code> / <code>Dex5-1</code> 多关节实时映射与手势库调度</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_05_voice_hri_autonomy.webp" alt="智能语音交互触发去遥控自主导览" width="100%" /><br />
      <strong>5. 智能语音交互触发去遥控自主导览</strong><br />
      <sub>10+ 语种全双工 RAG 企业知识问答 + Fail-Closed Skill-DAG 安全门控</sub>
    </td>
    <td width="50%" align="center">
      <img src="https://cdn.lllrobots.com/assets/gifs/studio_ops/op_rs_06_sim2real_physical_loop.webp" alt="仿真训练 vs 真机自主作业与实测验收 PoC" width="100%" /><br />
      <strong>6. 仿真训练 vs 真机自主作业与实测验收（PoC）</strong><br />
      <sub>GUMA 50Hz 全身实时防抖核护航，G1 双臂搬箱为场景 PoC 研发验证（受控测试 &gt;90%）</sub>
    </td>
  </tr>
</table>

---

## 1 秒运行开放标准校验与交互式可视化工具（零依赖）

基于 Python `3.10+` 标准库零依赖运行，按公开 [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) 协议校验任意 **L0–L6 三维语义地图 JSON**（多边形自交检测、禁行区锚点/路网穿行拦截与充电桩可达性），并一键导出离线单文件 **2D / 2.5D 等轴测交互式 HTML5 地图可视化报告**：

```bash
git clone https://github.com/guma-robots/guma-robots-studio.git && cd guma-robots-studio

# 1. 校验示例展厅 L0-L6 语义地图并导出离线交互式 HTML5 可视化
python3 tools/validate_semantic_map.py examples/sample_showroom_l0_l6.json --export-html map.html

# 2. 运行全部 18 项开放规范单元测试
python3 -IB -m unittest discover -s tests -v
```

> **边界说明**：`tools/validate_semantic_map.py` 仅实现公开 `guma_l0_l6_semantic_map/1.0` 接口规范与确定性几何安全校验，不含任何商业运行时、规划/大脑核心源码或专有权重。

---

## 系统架构

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_robots_studio_paper.png" alt="Robots Studio 控制回路架构图" width="100%" />
  </a>
</p>

*图 1：**Robots Studio** 控制回路架构 —— 将去遥控多模态人机交互触发、Fail-Closed 具身大脑 Skill-DAG 调度器、覆盖 15 个运行子系统的 32 项模块化 Studio 能力、基于前沿规划的自主空间探索与 L0–L6 三维语义记忆，以及宇树人形/四足机队的确定性硬安全包络统一为完整操作系统。**[观看 1080P 去遥控实机总览片（32 s MP4）](https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4)**。*

---

## 摘要（Abstract）

当前人形机器人与四足机器人在展厅、科研园区和工业场站中的实际运行，仍高度依赖 **1 对 1 人工手柄遥控** 与割裂的 ROS 2 单功能脚本——SLAM 建图、避障导航、语音对话、灵巧手控制和多机调度各自为政。

**Robots Studio** 是围绕两大核心原则构建的具身智能操作系统与空间车队控台：

1. **自主空间探索与持久化 L0–L6 三维语义记忆**：让机器人在未知场地免手柄自主建图，支持与 CAD/PDF 建筑平面图先验对齐（配准残差 `3.4 mm`），构建可检索的 **L0–L6 分层三维语义世界模型**，并实现“一次建图、全队同步”；
2. **去遥控全人机交互执行（Zero-Teleoperation Full-HRI）**：由 **具身大脑（Embodied Brain）** 将自然语言（10+ 语种全双工打断与自声回声屏蔽）、多模态视觉线索与自主任务链，经由 Fail-Closed 确定性 **Skill-DAG 安全闸门** 直接触发全部 **32 项模块化 Studio 能力**，在保留 5 类虚拟安全围栏与全局硬急停的前提下彻底移除日常运行中的手柄飞手。

---

## 1. 去遥控全人机交互范式

- **全人机交互自然触发**：15 大控台子系统中的全部 32 项运行能力均注册于统一技能总线，可由自然语言（10+ 语种、自定义唤醒词、三路语音管线）、多模态视觉/手势线索及定时自主巡检/导览排程直接触发。
- **Fail-Closed 确定性 Skill-DAG 安全闸门**：高层 LLM/VLM 规划与底层实时运控严格解耦；大脑发出的每条技能调用必须通过无环拓扑、运控状态合法性、电量/热约束、5 类虚拟安全围栏及全局急停优先级校验，任一条件不满足即 **Fail-Closed 安全拦停**。

---

## 2. 自主空间探索与 L0–L6 分层三维语义记忆

| 图层 | 数据表征 | 自主运行职责 |
|---|---|---|
| **L0 · 几何度量层** | 高密度三维激光点云与高程场 | 定位基准与 CAD/PDF 先验配准（`3.4 mm` 残差） |
| **L1 · 可通行性层** | 地面提取、坡度与台阶可通行栅格 | 足式与轮足通行可行性过滤 |
| **L2 · 安全围栏层** | **5 类虚拟安全围栏** | 禁行区、限速区、导航走廊、充电回充区、舞台包络硬边界 |
| **L3 · 空间拓扑层** | 多楼层地图页签、有向导览/巡检路网 | 多点确定性路径规划与靠右错峰通行规则 |
| **L4 · 命名锚点层** | 语义点位、回充桩与场景预设 | 跨机共享的人类可读任务目标点 |
| **L5 · 三维语义实体层** | 绑定物理展项/仪表/设备的 3D 语义框 | 实现度量–语义直连检索与讲解 |
| **L6 · 情景与企业记忆层** | 动态障碍实时分类 + PDF/Word/网址 RAG 知识库 | 有据可查的实时问答、动态风险感知与车队级记忆同步 |

---

## 3. Studio 全量模块化能力矩阵（`32` 项）

| 能力域 | 数量 | 模块化 Studio 能力 |
|---|---:|---|
| **1. 自主建图与空间记忆** | **6** | ① AI 自主探索建图 · ② 3D LiDAR + CAD/PDF 先验对齐（`3.4 mm`） · ③ 开机/按格自动重定位 · ④ L0–L6 9 层语义编辑器 · ⑤ 3D 展项语义框 · ⑥ 一次建图全队同步与多地图页签 |
| **2. 导航、安全与运控治理** | **7** | ⑦ 多点导览与巡检排程 · ⑧ `10 Hz` 3D 激光避障与错峰 · ⑨ 5 类虚拟安全围栏 · ⑩ 全局硬急停 · ⑪ 多档限速 · ⑫ 全套运控状态服务 · ⑬ 任务链暂停/恢复与轨迹管理 |
| **3. 全人机交互语音与大脑** | **7** | ⑭ 自然语言全技能触发 · ⑮ 全双工多语种对话（`10+` 语种） · ⑯ 企业 RAG 问答与网页抓取 · ⑰ 多角色切换 · ⑱ 授权 VIP 迎宾与手势识别 · ⑲ 对话工具调试器 · ⑳ 云/端三路语音管线 |
| **4. 全身表达与操作能力** | **4** | ㉑ 6 关节灵巧手控制（`Dex3-1` / `Dex5-1`） · ㉒ 原生联动 `Motion Studio` 节目播放 · ㉓ VR 遥操作与数采桥接 · ㉔ 双臂自主搬箱 *（场景 PoC 研发验证阶段，受控环境 &gt;90%）* |
| **5. 多机编队协同调度** | **4** | ㉕ 5 种参数化队形时间轴 · ㉖ 多机走廊自动错峰 · ㉗ 车队媒体/动作同步 · ㉘ 角色子账号与集群管理 |
| **6. 可观测性与边缘运维** | **4** | ㉙ `240p–1080p` 自适应 FPV · ㉚ 运营 KPI 复盘 · ㉛ CycloneDDS 网络健康诊断 · ㉜ 多机型抽象（`G1 / G1 EDU / B2 / B2-Ex / As2 X-EDU` 及 `Go2 EDU` 本地集成） |

> **硬件 SDK2 边界声明**：开放 SDK2 自主集成与二次开发仅适用于 **宇树 G1 / G1 EDU**、**Go2 EDU / Go2-W**、**B2 / B2-Ex** 与 **As2 X-EDU**；消费级 **Go2 AIR/PRO** 与 **As2 AIR/PRO** 官方不开放 SDK2。工业巡检演示画面基于 1:1 数字孪生构建以遵守客户现场 NDA。

---

## 4. 实机与控台演示

- **系统总览片（1080P MP4 · 32 s）**：[`vid_guma_robots_studio_zero_teleop_en_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4)
- **L0–L6 语义记忆 / 9 层控台**：[`vid_semantic_map_studio_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_semantic_map_studio_1080p.mp4) · [`rec_07_studio_9layer_semantic_map_1080p.mp4`](https://www.lllrobots.com/assets/media/rec_07_studio_9layer_semantic_map_1080p.mp4)
- **As2-W 油田巡检 / 灵巧手 6 关节**：[`vid_as2w_oilfield_mission_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_as2w_oilfield_mission_1080p.mp4) · [`rec_08_studio_dexhand_6joint_1080p.mp4`](https://www.lllrobots.com/assets/media/rec_08_studio_dexhand_6joint_1080p.mp4)
- **免登录在线 3D 沙盒体验**：[`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)

---

## 5. 公开接口规范与配套开源工具

- [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) · [`specs/skill_bus_manifest_v1.schema.json`](./specs/skill_bus_manifest_v1.schema.json)
- 配套开源工具仓：[`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench) · [`unitree-quadruped-inspection-mission`](https://github.com/guma-robots/unitree-quadruped-inspection-mission) · [`unitree-layered-semantic-map`](https://github.com/guma-robots/unitree-layered-semantic-map) · [`unitree-embodied-brain-v1`](https://github.com/guma-robots/unitree-embodied-brain-v1) · [`dexhand-can-protocol-tools`](https://github.com/guma-robots/dexhand-can-protocol-tools) · [`guma-motion-studio`](https://github.com/guma-robots/guma-motion-studio)

---

由 **GUMA Robots Systems Engineering** 维护（[`https://www.lllrobots.com/studio.html`](https://www.lllrobots.com/studio.html) · 在线 3D 沙盒：[`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)）。

---

## 配套开源生态与免登录在线工作台

- **免登录在线交互工作台**：[Robots Studio](https://www.lllrobots.com/studio-demo/) · [Motion Studio](https://www.lllrobots.com/motion-demo/) · [DAQ Center](https://www.lllrobots.com/daq-demo/)
- **2026 选型问答中心与开源工具**：[`lllrobots.com/guides/`](https://www.lllrobots.com/guides/?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio)（8 大赛道全指南） · [`humanoid-daq-audit`](https://github.com/guma-robots/humanoid-daq-audit)（`v1.0.0` 具身数采质检） · [`unitree-used-inspection-cli`](https://github.com/guma-robots/unitree-used-inspection-cli)（`v1.0.0` 48 项二手验机） · [`awesome-unitree-robotics`](https://github.com/guma-robots/awesome-unitree-robotics)（`v1.1.0` 全栈索引）
- **Hugging Face 开源基准数据集**：[`zbr/unitree-sim2real-preflight-bench`](https://huggingface.co/datasets/zbr/unitree-sim2real-preflight-bench) · [`zbr/unitree-2026-tco-roi-benchmark`](https://huggingface.co/datasets/zbr/unitree-2026-tco-roi-benchmark) · [`zbr/humanoid-stage-choreography-bench`](https://huggingface.co/datasets/zbr/humanoid-stage-choreography-bench) · [`zbr/used-embodied-robot-valuation-48pt-bench`](https://huggingface.co/datasets/zbr/used-embodied-robot-valuation-48pt-bench)
- **整机采购与维保生态**：[鼓马机器人商务报价 (`EXW/FOB/DDP`)](https://www.lllrobots.com/contact.html?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio) · [GoomRobot](https://goomrobot.com/?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio) · [机复宝 JiFuBao (`48 项验机`)](https://robotandpet.com/guides/48-point-video-inspection.html?utm_source=github&utm_medium=readme&utm_campaign=guma-robots-studio)
