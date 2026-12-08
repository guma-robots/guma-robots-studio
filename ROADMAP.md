# GUMA Robots Studio — Public Release Roadmap (`Coming Soon`)

This roadmap outlines the planned public artifacts for **`guma-robots/guma-robots-studio`**. Core production fleet runtime binaries, proprietary neural checkpoints, and fleet provisioning internals remain closed/commercially licensed.

## Phase 1 — Architecture & Interface Baseline (Released)
- [x] Full system architecture overview (`Zero-Teleoperation Full-HRI` + `Autonomous Spatial Exploration & L0–L6 Semantic Memory`)
- [x] Complete `32`-capability taxonomy across `6` operational domains & `15` console subsystems
- [x] Public JSON-Schema interface specifications (`specs/l0_l6_semantic_map_v1.schema.json`, `specs/skill_bus_manifest_v1.schema.json`)
- [x] Live 1080P real-hardware captures & browser 3D spatial sandbox (`https://www.lllrobots.com/studio-demo/`)
- [x] 10 standalone pure-Python companion open-source repositories (`433` passing unit tests) under `github.com/guma-robots`

## Phase 2 — Autonomous Exploration Benchmark & L0–L6 Sample Maps (`Coming Soon · Q1 2027`)
- [ ] Sanitized L0–L6 sample venue maps (point cloud metadata, 5-zone virtual geofences, topology graphs, semantic boxes)
- [ ] Reproducible frontier-exploration & relocalization evaluation harness (simulation-compatible)
- [ ] Validator CLI for `l0_l6_semantic_map_v1.schema.json`

## Phase 3 — Full-HRI Skill Bus Protocol & Plugin SDK (`Coming Soon · Planned`)
- [ ] Typed Skill Bus plugin manifest SDK for academic and enterprise extensions on Unitree G1 / B2 / As2
- [ ] Reference offline RAG + deterministic Skill-DAG safety-gate integration examples

## Closed / Commercial Licensing Boundary
- Production fleet OS runtime, voice/vision routing infrastructure, proprietary neural weights, and batch hardware provisioning pipelines are **not** open-sourced in this repository and are available under research and commercial licensing agreements.
