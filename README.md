<div align="center">

# GUMA Robots Studio

### Autonomous Spatial Exploration, L0–L6 3D Semantic Memory, and Zero-Teleoperation Full-HRI Embodied Brain Operating System

[![Paradigm](https://img.shields.io/badge/Paradigm-Zero--Teleop%20Full--HRI-0f172a?style=flat-square)](#1-zero-teleoperation-full-hri-paradigm)
[![Spatial Memory](https://img.shields.io/badge/Spatial%20Memory-L0--L6%203D%20Semantic%20Map-1d4ed8?style=flat-square)](#2-autonomous-spatial-exploration--l0l6-3d-semantic-memory)
[![Modular Skills](https://img.shields.io/badge/Studio%20Skill%20Bus-32%20Capabilities%20%C2%B7%2015%20Panels-047857?style=flat-square)](#3-modular-studio-capability-taxonomy-32-capabilities)
[![Open CLI](https://img.shields.io/badge/Open_CLI-validate__semantic__map.py_(18_Tests)-0284c7?style=flat-square)](#open-standard-cli-zero-dependency-1-second-run)
[![Core Runtime](https://img.shields.io/badge/Core%20Runtime-Coming%20Soon%20(Public%20Spec%20%26%20Demos)-b45309?style=flat-square)](#7-release-roadmap-coming-soon)
[![License](https://img.shields.io/badge/Spec%20%26%20Docs-Apache--2.0-475569?style=flat-square)](./LICENSE)

**[Quickstart CLI](#open-standard-cli-zero-dependency-1-second-run)** ·
**[Architecture](#system-architecture)** ·
**[Full-HRI Brain](#1-zero-teleoperation-full-hri-paradigm)** ·
**[L0–L6 Exploration](#2-autonomous-spatial-exploration--l0l6-3d-semantic-memory)** ·
**[32-Skill Matrix](#3-modular-studio-capability-taxonomy-32-capabilities)** ·
**[Comparison](#4-objective-engineering-comparison)** ·
**[Hardware Demos](#5-real-hardware--console-demonstrations)** ·
**[Public Schemas](#6-public-interface-specifications--companion-utilities)** ·
**[Roadmap](#7-release-roadmap-coming-soon)** ·
**[中文文档](./README_zh.md)**

<p>
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/gif_guma_robots_studio_zero_teleop.gif" alt="GUMA Robots Studio Zero-Teleoperation Autonomous Exploration and Full-HRI Hardware Demo" width="100%" />
  </a>
  <br />
  <sub><em>Live 3D LiDAR L0–L6 autonomous mapping, Unitree G1 zero-teleoperation voice/HRI dispatch, and Unitree As2-W autonomous industrial patrol &mdash; <strong><a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">click to watch the full 1080p film (32 s, MP4)</a></strong>.</em></sub>
</p>

</div>

---

## Open-Standard CLI (Zero-Dependency, 1-Second Run)

Validate any **`guma_l0_l6_semantic_map/1.0`** JSON map against [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) plus deterministic geometric/topological safety invariants (non-self-intersecting 5-zone geofences, prohibited-zone anchor/edge clearance, and dock reachability), and export a standalone zero-CDN interactive **2D / 2.5D Isometric HTML5 visualizer**:

```bash
git clone https://github.com/guma-robots/guma-robots-studio.git && cd guma-robots-studio

# 1. Validate the sample showroom L0-L6 semantic map & export interactive HTML5 viewer
python3 tools/validate_semantic_map.py examples/sample_showroom_l0_l6.json --export-html map.html

# 2. Run the full 18-test open-standard verification suite (Python 3.10+ stdlib only)
python3 -IB -m unittest discover -s tests -v
```

> **Scope & IP Boundary**: `tools/validate_semantic_map.py` implements only the public `guma_l0_l6_semantic_map/1.0` interchange schema & geometric safety checks. Proprietary production runtime binaries, neural checkpoints, and fleet internals are not distributed here.

---

## System Architecture

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_robots_studio_paper.png" alt="GUMA Robots Studio Closed-Loop System Architecture" width="100%" />
  </a>
</p>

*Figure 1: Closed-loop architecture of **GUMA Robots Studio** — unifying zero-teleoperation multimodal HRI triggers, a fail-closed Embodied Brain Skill-DAG orchestrator, 32 modular Studio capabilities across 15 operational subsystems, autonomous frontier-based spatial exploration with L0–L6 3D semantic memory, and deterministic hardware safety envelopes across Unitree humanoid and quadruped fleets. **[Watch the 1080p Zero-Teleoperation Real-Hardware Overview Film (32 s, MP4)](https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4)**.*

---

## Abstract

Real-world deployments of humanoid and quadruped robots in exhibitions, research campuses, and industrial facilities remain overwhelmingly bound to **1-to-1 human joystick teleoperation** and brittle, fragmented ROS 2 scripts in which SLAM, obstacle avoidance, conversational AI, dexterous manipulation, and multi-robot scheduling operate as disconnected silos.

**GUMA Robots Studio** is an embodied-intelligence operating system and spatial fleet console engineered around two foundational pillars:

1. **Autonomous Spatial Exploration & Persistent L0–L6 3D Semantic Memory** — enabling legged and humanoid robots to map unknown venues without manual joystick sweeps, align live 3D LiDAR point clouds against optional CAD/PDF architectural floorplan priors (`3.4 mm` registration residual), build a queryable **L0–L6 layered 3D semantic world model**, and synchronize annotated maps fleet-wide in one operation.
2. **Zero-Teleoperation Full-HRI Execution** — where an **Embodied Brain** translates natural speech (`10+` languages with full-duplex barge-in and self-voice echo shielding), visual/spatial cues, and autonomous mission schedules into **32 modular Studio capabilities** through a fail-closed deterministic **Skill-DAG safety gate**—removing manual RC operators from routine deployment while preserving hard virtual geofences and always-on hardware E-Stop guarantees.

> **Repository Scope & IP Notice**: This repository publishes the **system architecture, formal capability taxonomy, safety invariants, public JSON-Schema interface specifications (`specs/`), real-hardware demonstrations, and release roadmap (`Coming Soon`)**. Proprietary production runtime binaries, neural checkpoints, and fleet provisioning internals are not distributed here.

---

## 1. Zero-Teleoperation Full-HRI Paradigm

In conventional embodied demos, conversational AI only outputs synthesized speech while locomotion, navigation, posture changes, and gestures still rely on a hidden human operator holding a handheld controller. **GUMA Robots Studio** closes the full perception–cognition–action loop through an **Embodied Brain × Unified Skill Bus** architecture:

- **Full-HRI Natural Triggering**: Every operational capability available to human operators in the 15-panel Studio console—autonomous mapping, relocalization, multi-waypoint touring, speed governance, posture transitions, 6-joint dexterous hand gestures, motion-program execution, FPV telemetry, and enterprise RAG Q&A—is registered on a single typed **Skill Bus** invocable via:
  - **Spoken Natural Language**: `10+` languages, custom wake words, full-duplex barge-in, self-voice echo shielding, and a three-route speech pipeline (domestic low-latency cloud, overseas multi-region cloud, and local offline fallback).
  - **Multimodal Visual & Spatial Cues**: Authorized VIP visual greeting, visitor gesture recognition, and semantic-zone proximity triggers.
  - **Autonomous Mission Schedules**: Time- and event-triggered patrol/tour chains with deterministic pause, resume, and recovery.
- **Fail-Closed Deterministic Skill-DAG Safety Gate**:
  - High-level LLM/VLM reasoning is strictly decoupled from real-time motor actuation. Every Brain-emitted skill call must pass a deterministic **Skill-DAG precondition verifier** (acyclic dependency validation, active locomotion state check, battery/thermal envelope check, 5-zone virtual geofence containment, inter-robot staggering, and unconditional hardware E-Stop priority).
  - Any violated invariant halts execution cleanly (**fail-closed**) and returns a structured diagnostic to the dialogue layer rather than issuing unverified commands.

---

## 2. Autonomous Spatial Exploration & L0–L6 3D Semantic Memory

Rather than relying on manual teleoperated SLAM walks or flat 2D occupancy grids with hardcoded coordinates, GUMA Robots Studio maintains a persistent, fleet-shareable 3D semantic world model:

- **Frontier-Driven Autonomous Exploration**: Combines frontier and cognitive-plan exploration planning (inspired by CogniPlan / DARE exploration paradigms) with 3D LiDAR-inertial odometry (`Point-LIO` / `FAST-LIO`) and `10 Hz` 3D LiDAR dynamic obstacle avoidance so robots map unknown environments autonomously.
- **CAD / PDF Architectural Prior Alignment & Auto-Relocalization**: Aligns live 3D point clouds to CAD/PDF architectural floorplans (`3.4 mm` registration residual) and executes startup / grid-code automatic relocalization across power cycles.
- **L0–L6 Layered 3D Semantic World Model (`9`-Layer Spatial Editor)**:

| Layer | Representation | Operational Role in Autonomous Execution |
|---|---|---|
| **L0 – Metric Geometry** | High-density 3D LiDAR point cloud & elevation field | Ground-truth localization reference & CAD/PDF prior registration (`3.4 mm` residual) |
| **L1 – Traversability** | Ground-plane extraction, slope & curb traversability grid | Legged vs. wheeled-legged foothold & path feasibility filtering |
| **L2 – Safety Envelopes** | **5-zone virtual safety geofences** | Hard boundaries for prohibited zones, slow-speed zones, navigable corridors, dock/charging zones, and stage envelopes |
| **L3 – Spatial Topology** | Multi-map floor tabs, directed tour/patrol lane graphs | Deterministic multi-waypoint routing & right-hand corridor traffic rules |
| **L4 – Named Anchors** | Semantic waypoints, docking stations & venue presets | Human-readable goals shared across multi-robot task schedules |
| **L5 – 3D Semantic Entities** | 3D bounding boxes bound to physical exhibits, gauges & assets | Metric-to-semantic grounding (*"Take me to the B2 industrial booth and explain its payload"*) |
| **L6 – Episodic & Enterprise Memory** | Live dynamic obstacle classification + PDF/Word/Web RAG KB | Grounded Q&A, real-time hazard awareness, and fleet-wide memory synchronization |

- **Map Once, Sync Fleet-Wide**: Any explored and semantically annotated L0–L6 map synchronizes across heterogeneous fleet units in a single operation.

---

## 3. Modular Studio Capability Taxonomy (`32` Capabilities)

Audited directly from the production **15-panel console architecture** (`247` operational controls), all **32 capabilities** are uniformly exposed to both the visual console and the Zero-Teleoperation Full-HRI Embodied Brain:

| Domain | Count | Modular Capabilities (Console & Full-HRI Embodied Brain Triggerable) |
|---|---:|---|
| **1. Autonomous Mapping & Spatial Memory** | **6** | ① AI Auto-Exploration Mapping · ② 3D LiDAR + CAD/PDF Floorplan Prior Alignment (`3.4 mm` residual) · ③ Startup & Grid-Code Auto-Relocalization · ④ L0–L6 / 9-Layer Semantic Map Editor · ⑤ 3D Semantic Exhibit & Asset Bounding Boxes · ⑥ Map-Once Fleet-Wide Sync & Multi-Map Floor Tabs |
| **2. Navigation, Safety & Locomotion Control** | **7** | ⑦ Multi-Waypoint Exhibition Tour & Patrol Scheduling · ⑧ `10 Hz` 3D LiDAR Dynamic Obstacle Avoidance & Auto-Stagger · ⑨ 5-Zone Virtual Safety Geofences · ⑩ Always-On Global Hardware/Software E-Stop · ⑪ Variable Speed Governor (`0.4 / 1.0 / 2.0 / 3.0 m/s`) · ⑫ Full Locomotion State Services (Zero-Torque / Damping / Locked Stand / Sit / Stand-Up / Walk-Run / Adaptive Recovery) · ⑬ Task-Chain Pause/Resume & Trajectory Management |
| **3. Full-HRI Voice, Vision & Embodied Brain** | **7** | ⑭ Natural-Language Full-Skill Triggering (Zero Teleop) · ⑮ Full-Duplex Barge-In Multilingual Dialogue (`10+` languages + Wake Words + Echo Shielding) · ⑯ Enterprise PDF/Word RAG Q&A & One-Click Website KB Ingestion · ⑰ Role-Switched Personas (Guide / Support / Host) & Prompt Tuning · ⑱ Authorized VIP Visual Greeting & Visitor Gesture Interaction · ⑲ Live RAG & Tool-Call Conversation Debugger · ⑳ Three-Route Speech Pipeline (Domestic Cloud / Overseas Cloud / Local Offline Fallback) |
| **4. Whole-Body Expression & Manipulation** | **4** | ㉑ 6-Joint Dexterous Hand Control & Gesture Library (`Dex3-1` / `Dex5-1`) · ㉒ Native `GUMA Motion Studio` Whole-Body Action & Program Triggering · ㉓ VR Teleoperation & Imitation Data-Collection Bridge · ㉔ Dual-Arm Autonomous Box Carrying *(strictly R&D / scenario PoC validation scope; not claimed as unmanned-factory mass production)* |
| **5. Multi-Robot Fleet Orchestration** | **4** | ㉕ Multi-Robot Fleet Formation Timeline (`5` parametric shapes + scrub preview) · ㉖ Multi-Robot Auto-Staggered Corridor & Mission Dispatch · ㉗ Fleet Media & Action-Library Synchronization · ㉘ Role-Based Sub-Accounts & Multi-Robot Provisioning Manager |
| **6. Observability, Telemetry & Edge Ops** | **4** | ㉙ Adaptive `240p–1080p` Live FPV Video Monitoring · ㉚ Operational KPI Analytics & One-Line AI Session Recap · ㉛ Remote Diagnostics & CycloneDDS Network Health Verification · ㉜ Multi-Platform Unitree Fleet Abstraction (`G1 / G1 EDU / B2 / B2-W / As2 / As2-W`, plus `Go2` local exhibition/patrol integration) |

> **Hardware Scope Boundary**: Unified remote fleet management and L0–L6 autonomous semantic navigation target **Unitree G1 / G1 EDU** and industrial quadrupeds **B2 / B2-W / As2 / As2-W**. Consumer **Go2** operates via factory WebRTC without automated remote-SSH fleet hosting. Multi-robot choreography orchestration executes strictly on validated **Unitree G1 (29-DoF)** hardware.

---

## 4. Objective Engineering Comparison

| Dimension | Traditional RC / Joystick Demos | Fragmented ROS 2 Launch Scripts | **GUMA Robots Studio** |
|---|---|---|---|
| **Operator Dependency** | Continuous 1-to-1 skilled joystick pilot | Separate terminal operator per subsystem | **Zero-teleoperation full-HRI** (speech, vision, and schedules trigger all 32 skills) |
| **Spatial Mapping & Memory** | Manual driving; no persistent semantic map | Flat 2D occupancy grid + hardcoded XY points | **Autonomous frontier exploration + CAD priors (`3.4 mm`) + L0–L6 3D semantic memory** |
| **Brain-to-Action Coupling** | Disconnected chatbot + manual motion buttons | Ad-hoc LLM calls with unguarded actuation | **Embodied Brain × 32-skill bus behind fail-closed deterministic Skill-DAG safety gates** |
| **Multi-Robot Fleet Scaling** | Linearly scales human pilots (`N` robots = `N` pilots) | Manual per-host topic remapping & SSH scripts | **Map-Once Fleet-Wide Sync**, multi-map tabs, auto-staggered lanes, 5-formation timeline |
| **Safety Architecture** | Human reaction latency only | Scattered node-level checks | **5-zone virtual geofences + `10 Hz` 3D LiDAR avoidance + always-on hardware E-Stop** |
| **Enterprise Grounding** | Static scripted Q&A | Custom vector-DB plumbing per venue | Built-in **PDF/Word/Web RAG KB**, live tool-call debugger, `10+` languages & offline fallback |

---

## 5. Real-Hardware & Console Demonstrations

All previews below link directly to live 1080P real-hardware and console captures:

<p align="center">
  <a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">
    <img src="https://www.lllrobots.com/assets/github-media/arch_guma_robots_studio_paper.png" alt="GUMA Robots Studio Zero-Teleoperation Full-HRI and Autonomous Exploration Film" width="94%" />
  </a><br />
  <strong>System Overview Film: Zero-Teleoperation Full-HRI &amp; Autonomous Spatial Exploration (1080P)</strong><br />
  <sub>End-to-end physical hardware &amp; console walkthrough: frontier autonomous mapping, L0–L6 semantic memory, 32-skill Full-HRI Brain dispatch, and deterministic safety gates (<a href="https://www.lllrobots.com/assets/github-media/vid_guma_robots_studio_zero_teleop_en_1080p.mp4">Watch 1080P MP4 · 32 s</a>)</sub>
</p>

<table>
  <tr>
    <td width="50%" align="center">
      <a href="https://www.lllrobots.com/assets/github-media/vid_semantic_map_studio_1080p.mp4">
        <img src="https://www.lllrobots.com/assets/github-media/gif_semantic_map_studio.gif" alt="L0-L6 3D Semantic Spatial Memory" width="100%" />
      </a>
      <br />
      <strong>1. L0–L6 3D Semantic Spatial Memory</strong><br />
      <sub>Layered 3D point cloud, 5-zone virtual geofences, and queryable semantic exhibit boxes (<a href="https://www.lllrobots.com/assets/github-media/vid_semantic_map_studio_1080p.mp4">1080P MP4</a>)</sub>
    </td>
    <td width="50%" align="center">
      <a href="https://www.lllrobots.com/assets/media/rec_07_studio_9layer_semantic_map_1080p.mp4">
        <img src="https://www.lllrobots.com/assets/github-media/studio_ui_showcase.png" alt="Unified Spatial & Fleet Console" width="100%" />
      </a>
      <br />
      <strong>2. 9-Layer Spatial &amp; Fleet Console</strong><br />
      <sub>15-panel operator console, CAD prior alignment, and fleet synchronization (<a href="https://www.lllrobots.com/assets/media/rec_07_studio_9layer_semantic_map_1080p.mp4">1080P MP4</a>)</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="https://www.lllrobots.com/assets/github-media/vid_as2w_oilfield_mission_1080p.mp4">
        <img src="https://www.lllrobots.com/assets/github-media/gif_as2w_oilfield_mission.gif" alt="Unitree As2-W Autonomous Outdoor Patrol" width="100%" />
      </a>
      <br />
      <strong>3. Autonomous Outdoor Quadruped Patrol</strong><br />
      <sub>Real Unitree As2-W wheeled-legged oilfield waypoint patrol &amp; telemetry (<a href="https://www.lllrobots.com/assets/github-media/vid_as2w_oilfield_mission_1080p.mp4">1080P MP4</a>)</sub>
    </td>
    <td width="50%" align="center">
      <a href="https://www.lllrobots.com/assets/github-media/vid_g1_box_carrying_1080p.mp4">
        <img src="https://www.lllrobots.com/assets/github-media/gif_g1_box_carrying.gif" alt="Unitree G1 Dual-Arm Manipulation PoC" width="100%" />
      </a>
      <br />
      <strong>4. Dual-Arm Loco-Manipulation (R&amp;D PoC)</strong><br />
      <sub>Controlled lab PoC evaluation of perception-guided dual-arm box carrying (<a href="https://www.lllrobots.com/assets/github-media/vid_g1_box_carrying_1080p.mp4">1080P MP4</a>)</sub>
    </td>
  </tr>
</table>

**Additional 1080P Subsystem Captures**:
- **Zero-Joystick Frontier Autonomous Spatial Exploration**: [`studio_feat_01_auto_explore.mp4`](https://www.lllrobots.com/assets/media/studio_feat_01_auto_explore.mp4)
- **Embodied Brain Persona & Full-HRI Skill Triggering**: [`studio_feat_10_ai_prompt.mp4`](https://www.lllrobots.com/assets/media/studio_feat_10_ai_prompt.mp4)
- **6-Joint Dexterous Hand Control & Gesture Library**: [`rec_08_studio_dexhand_6joint_1080p.mp4`](https://www.lllrobots.com/assets/media/rec_08_studio_dexhand_6joint_1080p.mp4)
- **Autonomous Showroom Navigation & Visitor Greeting**: [`studio_showroom_nav_hero_loop_v1.mp4`](https://www.lllrobots.com/assets/media/studio_showroom_nav_hero_loop_v1.mp4)
- **Interactive Browser 3D Spatial Sandbox (No Login Required)**: [`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)

---

## 6. Public Interface Specifications & Companion Utilities

### Public JSON-Schema Interface Contracts (Included in This Repository)
- [`specs/l0_l6_semantic_map_v1.schema.json`](./specs/l0_l6_semantic_map_v1.schema.json) — Public interchange schema for L0–L6 layered 3D semantic maps, CAD prior alignment metadata, 5-zone virtual geofences, and semantic exhibit bounding boxes.
- [`specs/skill_bus_manifest_v1.schema.json`](./specs/skill_bus_manifest_v1.schema.json) — Public contract for typed Full-HRI Skill Bus manifests and fail-closed Skill-DAG precondition & safety-interlock descriptors.

### Supporting Open-Source Engineering Utilities (Live Today under `guma-robots`)
While the full production `GUMA Robots Studio` runtime remains proprietary, we maintain standalone, pure-Python open-source companion modules covering key subsystems:

| Companion Repository | Subsystem Focus |
|---|---|
| [`unitree-embodied-brain-v1`](https://github.com/guma-robots/unitree-embodied-brain-v1) | Per-robot fail-closed Skill-DAG safety gate, zero-key offline planner & local audit console |
| [`unitree-layered-semantic-map`](https://github.com/guma-robots/unitree-layered-semantic-map) | L0–L6 layered 3D semantic map builder, geofence validator & browser viewer |
| [`unitree-quadruped-inspection-mission`](https://github.com/guma-robots/unitree-quadruped-inspection-mission) | Waypoint patrol mission verifier, low-battery RTH & browser telemetry console |
| [`unitree-sim2real-preflight-bench`](https://github.com/guma-robots/unitree-sim2real-preflight-bench) | `cyclonedds-doctor` ROS 2 / DDS preflight diagnostics & network readiness bench |
| [`dexhand-can-protocol-tools`](https://github.com/guma-robots/dexhand-can-protocol-tools) | Multi-finger dexterous hand CAN protocol parser, frame auditor & hardware diagnostics |
| [`unitree-sonic-quest3-teleop`](https://github.com/guma-robots/unitree-sonic-quest3-teleop) | Meta Quest 3 + SONIC whole-body teleoperation & imitation data-collection bridge |
| [`guma-unitree-devkit`](https://github.com/guma-robots/guma-unitree-devkit) | Unified CLI entrypoint and integration suite across all 10 open-source utilities |

---

## 7. Release Roadmap (`Coming Soon`)

See [`ROADMAP.md`](./ROADMAP.md) for milestone details.

| Milestone | Status | Public Scope |
|---|---|---|
| **System Architecture, 32-Skill Taxonomy & Public JSON Schemas** | **Released (This Repo)** | Architecture overview, safety invariants, `specs/*.schema.json`, and 1080P hardware captures |
| **10 Standalone Pure-Python Companion Utilities** | **Live Now** | Independent runnable tools with `433` unit tests under [`github.com/guma-robots`](https://github.com/guma-robots) |
| **Autonomous Exploration Benchmark & L0–L6 Sample Maps** | **Coming Soon (Q1 2027)** | Open benchmark scenes for frontier exploration and L0–L6 semantic relocalization evaluation |
| **Full-HRI Skill Bus Protocol & Third-Party Plugin SDK** | **Coming Soon (Planned)** | Typed manifest SDK for academic and enterprise extensions on Unitree G1 / B2 / As2 |
| **Core Production Fleet OS & Provisioning Runtime** | **Closed / Commercial License** | Core production runtime and weights are not open-sourced; available via research & commercial licensing |

---

## 8. Citation

If our architecture, L0–L6 semantic map taxonomy, or companion open-source utilities assist your research or engineering, please cite:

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

Maintained by **GUMA Robots Systems Engineering** ([`https://www.lllrobots.com/en/studio.html`](https://www.lllrobots.com/en/studio.html) · Live 3D Sandbox: [`https://www.lllrobots.com/studio-demo/`](https://www.lllrobots.com/studio-demo/)).  
Hardware targets: Genuine Unitree G1 / G1 EDU, B2 / B2-W, and As2 / As2-W platforms (plus Go2 local patrol/interaction integration).
