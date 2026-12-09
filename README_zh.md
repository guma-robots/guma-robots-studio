<div align="center">

# GUMA Robots Studio

### 面向宇树机器人集群的自主空间探索、L0–L6 三维语义记忆与去遥控全人机交互具身大脑操作系统

[![交互范式](https://img.shields.io/badge/交互范式-去遥控%20全人机交互-0f172a?style=flat-square)](#1-去遥控全人机交互范式)
[![空间记忆](https://img.shields.io/badge/空间记忆-L0--L6%20三维语义世界模型-1d4ed8?style=flat-square)](#2-自主空间探索与-l0l6-分层三维语义记忆)
[![技能总线](https://img.shields.io/badge/Studio%20技能总线-32%20项能力%20%C2%B7%2015%20大面板-047857?style=flat-square)](#3-studio-全量模块化能力矩阵32-项)
[![开放校验工具](https://img.shields.io/badge/开放工具-validate__semantic__map.py（18_单测）-0284c7?style=flat-square)](#1-秒运行开放标准校验与交互式可视化工具零依赖)
[![核心引擎](https://img.shields.io/badge/核心运行时-Coming%20Soon（公开架构与演示）-b45309?style=flat-square)](#7-发布路线图coming-soon)
[![协议](https://img.shields.io/badge/文档与接口规范-Apache--2.0-475569?style=flat-square)](./LICENSE)

**[1 秒快速验证](#1-秒运行开放标准校验与交互式可视化工具零依赖)** ·
**[系统架构](#系统架构)** ·
**[去遥控具身大脑](#1-去遥控全人机交互范式)** ·
**[自主探索与 L0–L6 记忆](#2-自主空间探索与-l0l6-分层三维语义记忆)** ·
**[32 项能力矩阵](#3-studio-全量模块化能力矩阵32-项)** ·
**[客观工程对比](#4-客观工程能力对比)** ·
**[实机演示](#5-实机与控台演示)** ·
**[公开接口规范](#6-公开接口规范与配套开源工具)** ·
**[路线图](#7-发布路线图coming-soon)** ·
**[English README](./README.md)**

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/gif_guma_robots_studio_zero_teleop.gif" alt="GUMA Robots Studio 去遥控自主探索与全人机交互实机演示" width="100%" />
  </a>
  <br />
  <sub><em>三维激光点云 L0–L6 实时建图、Unitree G1 去遥控语音调度导览与 As2-W 自主工业巡检 &mdash; <strong><a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">点击观看完整 1080P 实拍总览片（32 s MP4）</a></strong>。</em></sub>
</p>

</div>

---

## 1 秒运行开放标准校验与交互式可视化工具（零依赖）

基于 Python `3.10+` 标准库零依赖运行，直接按公开 [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) 协议校验任意 **L0–L6 三维语义地图 JSON**（覆盖多边形自交检测、禁行区锚点/路网穿行拦截与充电桩可达性），并一键导出离线单文件 **2D / 2.5D 等轴测交互式 HTML5 地图可视化报告**：

```bash
git clone https://github.com/guma-robots/guma-robots-studio.git && cd guma-robots-studio

# 1. 校验示例展厅 L0-L6 语义地图并导出离线交互式 HTML5 可视化
python3 tools/validate_semantic_map.py examples/sample_showroom_l0_l6.json --export-html map.html

# 2. 运行全部 18 项开放规范单元测试
python3 -IB -m unittest discover -s tests -v
```

> **边界说明**：`tools/validate_semantic_map.py` 仅实现公开 `guma_l0_l6_semantic_map/1.0` 接口规范与确定性几何安全校验，不含任何商业运行时源码或专有权重。

---

## 系统架构

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_robots_studio_paper.png" alt="GUMA Robots Studio 闭环系统架构图" width="100%" />
  </a>
</p>

*图 1：**GUMA Robots Studio** 闭环系统架构 —— 将去遥控多模态人机交互触发、Fail-Closed 具身大脑 Skill-DAG 调度器、覆盖 15 个运行子系统的 32 项模块化 Studio 能力、基于前沿规划的自主空间探索与 L0–L6 三维语义记忆，以及宇树人形/四足机队的确定性硬安全包络统一为完整操作系统。**[观看 1080P 去遥控实机与自主空间探索总览片（32 s MP4）](https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4)**。*

---

## 摘要（Abstract）

当前人形机器人与四足机器人在展厅、科研园区和工业场站中的实际运行，仍高度依赖 **1 对 1 人工手柄遥控** 与割裂的 ROS 2 单功能脚本——SLAM 建图、避障导航、语音对话、灵巧手控制和多机调度各自为政。

**GUMA Robots Studio** 是围绕两大核心原则构建的具身智能操作系统与空间车队控台：

1. **自主空间探索与持久化 L0–L6 三维语义记忆**：让机器人在未知场地免手柄自主建图，支持与 CAD/PDF 建筑平面图先验对齐（配准残差 `3.4 mm`），构建可检索的 **L0–L6 分层三维语义世界模型**，并实现“一次建图、全队同步”；
2. **去遥控全人机交互执行（Zero-Teleoperation Full-HRI）**：由 **具身大脑（Embodied Brain）** 将自然语言（10+ 语种全双工打断与自声回声屏蔽）、多模态视觉线索与自主任务链，经由 Fail-Closed 确定性 **Skill-DAG 安全闸门** 直接触发全部 **32 项模块化 Studio 能力**，在保留 5 类虚拟安全围栏与全局硬急停的前提下彻底移除日常运行中的手柄飞手。

> **仓库边界声明**：本仓公开**系统架构、能力分类法、安全不变量、JSON-Schema 接口规范（`specs/`）、真实实机演示及发布路线图（`Coming Soon`）**；核心生产运行时源码、专有权重与车队运维内部组件不在本仓分发。

---

## 1. 去遥控全人机交互范式

在传统具身演示中，大模型仅负责语音播报，移动、导览、姿态切换和动作触发仍需后台人员握持手柄操作。**GUMA Robots Studio** 通过 **具身大脑 × 统一技能总线（Unified Skill Bus）** 打通完整感知–认知–执行闭环：

- **全人机交互自然触发**：15 大控台子系统中的全部 32 项运行能力（自主建图、开机重定位、多点导览、速度治理、姿态状态服务、6 关节灵巧手手势、动作编排播放、FPV 监控与企业 RAG 问答）均注册于统一技能总线，可直接由以下三类入口触发：
  - **自然语音**：支持 `10+` 语种、自定义唤醒词、全双工打断、自声回声屏蔽，以及覆盖国内云端、海外多区域云端与本地离线兜底的三路语音管线；
  - **多模态视觉与空间线索**：授权 VIP 视觉迎宾、访客手势识别与语义区接近触发；
  - **自主任务排程**：支持定时巡检/导览任务链自动暂停、恢复与异常接管。
- **Fail-Closed 确定性 Skill-DAG 安全闸门**：
  - 高层 LLM/VLM 规划与底层实时运控严格解耦；大脑发出的每条技能调用必须通过确定性 **Skill-DAG 前置校验**（无环拓扑、运控状态合法性、电量/热约束、5 类虚拟安全围栏包含性、多机错峰走廊及全局急停最高优先级）；
  - 任意安全不变量不满足即 **Fail-Closed 安全拦停** 并向对话层返回可解释状态，杜绝未校验动作下发真机。

---

## 2. 自主空间探索与 L0–L6 分层三维语义记忆

不同于人工摇手柄扫图或缺乏语义的二维栅格地图，GUMA Robots Studio 维护面向多机共享的持久化三维语义世界模型：

- **前沿驱动自主空间探索**：融合前沿与认知探索规划范式（参考 CogniPlan / DARE 架构思想）、三维激光惯性里程计（`Point-LIO` / `FAST-LIO`）及 `10 Hz` 三维激光实时避障，实现未知场地免遥控自主探索建图。
- **CAD/PDF 户型先验对齐与自动重定位**：支持实时三维点云与建筑平面图先验配准（残差 `3.4 mm`），并支持断电重启后的开机/按格自动重定位。
- **L0–L6 分层三维语义世界模型（9 层空间编辑器）**：

| 图层 | 数据表征 | 自主运行职责 |
|---|---|---|
| **L0 · 几何度量层** | 高密度三维激光点云与高程场 | 定位基准与 CAD/PDF 先验配准（`3.4 mm` 残差） |
| **L1 · 可通行性层** | 地面提取、坡度与台阶可通行栅格 | 足式与轮足通行可行性过滤 |
| **L2 · 安全围栏层** | **5 类虚拟安全围栏** | 禁行区、限速区、导航走廊、充电回充区、舞台包络硬边界 |
| **L3 · 空间拓扑层** | 多楼层地图页签、有向导览/巡检路网 | 多点确定性路径规划与靠右错峰通行规则 |
| **L4 · 命名锚点层** | 语义点位、回充桩与场景预设 | 跨机共享的人类可读任务目标点 |
| **L5 · 三维语义实体层** | 绑定物理展项/仪表/设备的 3D 语义框 | 实现“带我去看 B2 工业机器狗展位并介绍负载”的度量–语义直连 |
| **L6 · 情景与企业记忆层** | 动态障碍实时分类 + PDF/Word/网址 RAG 知识库 | 有据可查的实时问答、动态风险感知与车队级记忆同步 |

- **一次建图、全队同步**：单机探索并完成语义标注的 L0–L6 地图可一键同步至异构宇树机队成员。

---

## 3. Studio 全量模块化能力矩阵（`32` 项）

直接核验自生产环境 **15 大控台面板架构**（`247` 项活跃运行控件），全部 **32 项能力** 均支持控台操作与具身大脑全人机交互双重触发：

| 能力域 | 数量 | 模块化 Studio 能力（支持控台操作及全人机交互具身大脑直接调度） |
|---|---:|---|
| **1. 自主建图与空间记忆** | **6** | ① AI 自主探索建图 · ② 三维激光 + CAD/PDF 户型先验对齐（`3.4 mm` 残差） · ③ 开机与按格自动重定位 · ④ L0–L6 / 9 层语义地图编辑器 · ⑤ 3D 展项/设备语义框 · ⑥ 一次建图全队同步与多地图页签 |
| **2. 导航、安全与运控治理** | **7** | ⑦ 多点展厅导览与巡检排程 · ⑧ `10 Hz` 三维激光动态避障与多机错峰 · ⑨ 5 类虚拟安全围栏 · ⑩ 常驻全局软硬件急停 · ⑪ 多档导航速度限制（`0.4 / 1.0 / 2.0 / 3.0 m/s`） · ⑫ 全套运控状态服务（零力矩/阻尼/锁定站立/坐下/起身/走跑/自适应恢复） · ⑬ 任务链暂停/恢复与轨迹管理 |
| **3. 全人机交互语音、视觉与具身大脑** | **7** | ⑭ 自然语言触发全量技能（彻底去遥控） · ⑮ 全双工打断多语种对话（`10+` 语种 + 自定义唤醒词 + 自声屏蔽） · ⑯ 企业 PDF/Word RAG 问答与一键网址知识库抓取 · ⑰ 导览/客服/主持多角色切换与 Prompt 调优 · ⑱ 授权 VIP 视觉迎宾与访客手势交互 · ⑲ 实时 RAG 与技能调用对话调试器 · ⑳ 国内云/海外云/本地离线三路语音管线 |
| **4. 全身表达与操作能力** | **4** | ㉑ 6 关节灵巧手精细控制与手势库（`Dex3-1` / `Dex5-1`） · ㉒ 原生联动 `GUMA Motion Studio` 全身动作与节目播放 · ㉓ VR 遥操作与模仿学习数据采集桥接 · ㉔ 双臂自主搬箱 *（严格限定为研发/场景 PoC 验证阶段，不宣称为无人工厂量产交付）* |
| **5. 多机编队协同调度** | **4** | ㉕ 多机队形编排时间轴（5 种参数化队形与拖拽预演） · ㉖ 多机走廊自动错峰与任务下发 · ㉗ 车队媒体与动作库一键同步 · ㉘ 角色子账号与多机配置管理 |
| **6. 可观测性、遥测与边缘运维** | **4** | ㉙ 自适应 `240p–1080p` 实时 FPV 图传监控 · ㉚ 运营 KPI 统计与一句话 AI 会话复盘 · ㉛ 远程诊断与 CycloneDDS 网络健康校验 · ㉜ 多机型宇树机队抽象（`G1 / G1 EDU / B2 / B2-W / As2 / As2-W`，及 `Go2` 本地展示/巡检集成） |

> **硬件边界说明**：统一远程车队托管与 L0–L6 自主语义导航以 **宇树 G1 / G1 EDU** 及工业四足 **B2 / B2-W / As2 / As2-W** 为主力；消费级 **Go2** 采用原厂 WebRTC 通信，暂不支持远程 SSH 托管；多机编排仅在经验证的 **宇树 G1（29-DoF）** 平台交付。

---

## 4. 客观工程能力对比

| 对比维度 | 传统人工手柄遥控演示 | 割裂式 ROS 2 命令行脚本 | **GUMA Robots Studio** |
|---|---|---|---|
| **人力操作依赖** | 需 1 对 1 熟练飞手全程握持遥控器 | 各子系统独立终端值守 | **去遥控全人机交互**（语音、视觉与任务链直调 32 项能力） |
| **空间建图与记忆** | 人工推/摇建图，无语义理解 | 平面 2D 栅格图 + 写死坐标 | **前沿自主探索 + CAD 先验（`3.4 mm`）+ L0–L6 三维语义记忆** |
| **大脑与执行耦合** | 对话盒子与运动遥控完全割裂 | 临时 LLM 脚本缺乏硬安全闸门 | **具身大脑 × 32 技能总线 + Fail-Closed 确定性 Skill-DAG 闸门** |
| **多机集群扩展** | 人力随机器人数线性增长 | 逐台改 Topic 与多窗口 SSH | **一次建图全队同步**、多楼层页签、走廊错峰与 5 队形时间轴 |
| **安全防护机制** | 仅依赖人工肉眼反应 | 分散节点校验无统一兜底 | **5 类虚拟安全围栏 + `10 Hz` 3D 激光避障 + 常驻全局硬急停** |
| **企业知识接入** | 静态写死话术 | 需按现场手写向量库胶水 | 内置 **PDF/Word/网址 RAG 知识库**、实时调试器、10+ 语种与离线兜底 |

---

## 5. 实机与控台演示

- **系统总览片 · 去遥控全人机交互与自主空间探索（1080P）**：[`vid_guma_robots_studio_zero_teleop_en_1080p.mp4`](https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4)（覆盖前沿自主建图、L0–L6 三维语义记忆、32 项技能自然语言直调与硬安全包络实测）
- **L0–L6 三维语义空间记忆与安全围栏**：[`gif_semantic_map_studio.gif`](https://www.lllrobots.com/assets/github-media/gif_semantic_map_studio.gif) · [`1080P MP4`](https://www.lllrobots.com/assets/github-media/vid_semantic_map_studio_1080p.mp4)
- **9 层语义地图与多机控台实录**：[`studio_ui_showcase.png`](https://www.lllrobots.com/assets/github-media/studio_ui_showcase.png) · [`1080P MP4`](https://www.lllrobots.com/assets/media/rec_07_studio_9layer_semantic_map_1080p.mp4)
- **免遥控前沿自主探索建图**：[`studio_feat_01_auto_explore.mp4`](https://www.lllrobots.com/assets/media/studio_feat_01_auto_explore.mp4)
- **宇树 As2-W 轮足户外油田自主巡检**：[`gif_as2w_oilfield_mission.gif`](https://www.lllrobots.com/assets/github-media/gif_as2w_oilfield_mission.gif) · [`1080P MP4`](https://www.lllrobots.com/assets/github-media/vid_as2w_oilfield_mission_1080p.mp4)
- **具身大脑技能触发与 6 关节灵巧手控制**：[`studio_feat_10_ai_prompt.mp4`](https://www.lllrobots.com/assets/media/studio_feat_10_ai_prompt.mp4) · [`rec_08_studio_dexhand_6joint_1080p.mp4`](https://www.lllrobots.com/assets/media/rec_08_studio_dexhand_6joint_1080p.mp4)
- **双臂搬箱工程验证（研发 / PoC 阶段）**：[`gif_g1_box_carrying.gif`](https://www.lllrobots.com/assets/github-media/gif_g1_box_carrying.gif) · [`1080P MP4`](https://www.lllrobots.com/assets/github-media/vid_g1_box_carrying_1080p.mp4)
- **免登录在线 3D 空间沙箱体验**：[`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)

---

## 6. 公开接口规范与配套开源工具

- **本仓公开 Schema 规范**：
  - [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) — L0–L6 分层三维语义地图与 5 类安全围栏交换规范
  - [`specs/skill_bus_manifest_v1.schema.json`](./specs/skill_bus_manifest_v1.schema.json) — 全人机交互技能总线与 Fail-Closed Skill-DAG 前置契约规范
- **已开源配套工具仓（`github.com/guma-robots`）**：
  - [`unitree-embodied-brain-v1`](https://github.com/guma-robots/unitree-embodied-brain-v1) · [`unitree-layered-semantic-map`](https://github.com/guma-robots/unitree-layered-semantic-map) · [`unitree-quadruped-inspection-mission`](https://github.com/guma-robots/unitree-quadruped-inspection-mission) · [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench) · [`dexhand-can-protocol-tools`](https://github.com/guma-robots/dexhand-can-protocol-tools) · [`unitree-sonic-quest3-teleop`](https://github.com/guma-robots/unitree-sonic-quest3-teleop) · [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit)

---

## 7. 发布路线图（`Coming Soon`）

详见 [`ROADMAP.md`](./ROADMAP.md)。

| 阶段里程碑 | 当前状态 | 公开范围 |
|---|---|---|
| **系统架构、32 项技能分类法与公开 JSON Schema** | **已发布（本仓）** | 架构说明、安全不变量、`specs/*.schema.json` 与 1080P 实机演示 |
| **10 个纯 Python 独立配套开源工具仓** | **已上线** | `github.com/guma-robots` 现役可运行工具链（`433` 项单测全绿） |
| **自主空间探索基准与 L0–L6 示例地图集** | **Coming Soon (2027 Q1)** | 面向前沿探索与语义重定位评测的公开测试场景 |
| **全人机交互技能总线协议与插件 SDK** | **Coming Soon（规划中）** | 供高校与企业接入第三方技能的类型化 Manifest SDK |
| **核心生产车队操作系统与装机运行时** | **闭源 / 商业与科研授权** | 核心生产源码与权重不公开发布，按科研/商业授权提供 |

---

## 8. 引用格式（BibTeX）

```bibtex
@misc{guma2026robotsstudio,
  title        = {GUMA Robots Studio: Autonomous Spatial Exploration, L0--L6 3D Semantic Memory, and Zero-Teleoperation Full-HRI Embodied Brain Operating System},
  author       = {GUMA Robots Systems Engineering Team},
  year         = {2026},
  howpublished = {\url{https://github.com/guma-robots/guma-robots-studio}},
  note         = {System architecture specification, 32-skill taxonomy, and spatial autonomy suite for Unitree fleets}
}
```

---

由 **GUMA Robots Systems Engineering** 维护（[`https://www.lllrobots.com/studio.html`](https://www.lllrobots.com/studio.html) · 在线 3D 沙箱：[`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)）。  
适配平台：宇树 G1 / G1 EDU、B2 / B2-W、As2 / As2-W（以及 Go2 本地展示/巡检集成）。
