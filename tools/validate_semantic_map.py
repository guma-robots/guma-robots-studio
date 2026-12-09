#!/usr/bin/env python3
"""Zero-dependency validator and interactive 2D/2.5D HTML visualizer for GUMA L0-L6 Semantic Maps.

Validates JSON maps against the public `guma_l0_l6_semantic_map/1.0` interchange
specification (`specs/l0_l6_semantic_map_v1.schema.json`) plus deterministic geometric
and topological safety invariants (non-self-intersecting geofences, anchor containment,
prohibited-zone edge clearance, and dock connectivity).

Zero external dependencies (Python 3.10+ standard library only).
"""

from __future__ import annotations

import argparse
import collections
import html
import json
import math
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, Sequence

SCHEMA_VERSION = "guma_l0_l6_semantic_map/1.0"
MAP_ID_RE = re.compile(r"^[a-z0-9][a-z0-9_-]{1,63}$")
SHA256_RE = re.compile(r"^[a-f0-9]{64}$")

VALID_TOP_KEYS = frozenset({
    "schema_version",
    "map_id",
    "floor_label",
    "coordinate_frame",
    "cad_prior",
    "layers",
    "fleet_sync",
})
VALID_FRAMES = frozenset({"map", "odom_aligned"})
VALID_CAD_FORMATS = frozenset({"dxf", "dwg", "pdf", "none"})
VALID_PC_FORMATS = frozenset({"pcd", "ply", "las"})
VALID_ODOM_SOURCES = frozenset({"point_lio", "fast_lio", "external_slam"})
VALID_ZONE_TYPES = frozenset({
    "prohibited",
    "slow_speed",
    "navigable_corridor",
    "charging_dock",
    "stage_envelope",
})
VALID_LANE_RULES = frozenset({"right_hand_keep", "bidirectional", "single_file"})
VALID_RAG_SOURCES = frozenset({"pdf", "docx", "web_crawl", "structured_faq"})

MAX_JSON_DEPTH = 64
MAX_JSON_INT_DIGITS = 30
MAX_COORD_ABS_M = 100_000.0


class StrictJSONError(ValueError):
    """Raised on malformed JSON, duplicate keys, NaN/Inf, or bounded-depth violations."""


@dataclass(frozen=True)
class Finding:
    code: str
    severity: str  # "error" | "warning"
    path: str
    message: str


@dataclass(frozen=True)
class ValidationSummary:
    map_id: str
    schema_version: str
    passed: bool
    cad_residual_mm: float | None
    zone_counts: dict[str, int]
    anchor_count: int
    edge_count: int
    entity_count: int
    reachable_anchors_from_dock: int | None
    error_count: int
    warning_count: int
    errors: tuple[Finding, ...]
    warnings: tuple[Finding, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "map_id": self.map_id,
            "schema_version": self.schema_version,
            "passed": self.passed,
            "cad_residual_mm": self.cad_residual_mm,
            "zone_counts": self.zone_counts,
            "anchor_count": self.anchor_count,
            "edge_count": self.edge_count,
            "entity_count": self.entity_count,
            "reachable_anchors_from_dock": self.reachable_anchors_from_dock,
            "error_count": self.error_count,
            "warning_count": self.warning_count,
            "errors": [asdict(f) for f in self.errors],
            "warnings": [asdict(f) for f in self.warnings],
        }


def _reject_dup_keys(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    out: dict[str, Any] = {}
    for k, v in pairs:
        if k in out:
            raise StrictJSONError(f"duplicate JSON key '{k}' is not allowed")
        out[k] = v
    return out


def _reject_constant(val: str) -> Any:
    raise StrictJSONError(f"non-standard JSON constant '{val}' is not allowed")


def _parse_float(raw_num: str) -> float:
    try:
        v = float(raw_num)
    except (ValueError, OverflowError) as exc:
        raise StrictJSONError(f"float '{raw_num}' cannot be parsed") from exc
    if not math.isfinite(v):
        raise StrictJSONError(f"float '{raw_num}' is not finite")
    return v


def _parse_int(raw_num: str) -> int:
    digits = raw_num[1:] if raw_num.startswith("-") else raw_num
    if len(digits) > MAX_JSON_INT_DIGITS:
        raise StrictJSONError(f"integer length {len(digits)} exceeds limit {MAX_JSON_INT_DIGITS}")
    return int(raw_num)


def _check_depth(raw: str) -> None:
    depth = 0
    in_str = False
    esc = False
    for ch in raw:
        if in_str:
            if esc:
                esc = False
            elif ch == "\\":
                esc = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch in "{[":
            depth += 1
            if depth > MAX_JSON_DEPTH:
                raise StrictJSONError(f"JSON nesting depth exceeds {MAX_JSON_DEPTH}")
        elif ch in "}]":
            depth = max(0, depth - 1)


def strict_json_loads(raw: str) -> Any:
    if not isinstance(raw, str):
        raise StrictJSONError("JSON input must be a string")
    _check_depth(raw)
    try:
        return json.loads(
            raw,
            object_pairs_hook=_reject_dup_keys,
            parse_constant=_reject_constant,
            parse_float=_parse_float,
            parse_int=_parse_int,
        )
    except StrictJSONError:
        raise
    except (json.JSONDecodeError, ValueError, RecursionError) as exc:
        raise StrictJSONError(str(exc)) from exc


def _is_finite_number(v: Any) -> bool:
    return not isinstance(v, bool) and isinstance(v, (int, float)) and math.isfinite(float(v))


def _polygon_area_2d(pts: Sequence[tuple[float, float]]) -> float:
    acc = 0.0
    n = len(pts)
    for i in range(n):
        x1, y1 = pts[i]
        x2, y2 = pts[(i + 1) % n]
        acc += x1 * y2 - x2 * y1
    return abs(acc) * 0.5


def _orient(a: tuple[float, float], b: tuple[float, float], c: tuple[float, float]) -> float:
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _on_segment(a: tuple[float, float], b: tuple[float, float], p: tuple[float, float], eps: float = 1e-9) -> bool:
    return (
        min(a[0], b[0]) - eps <= p[0] <= max(a[0], b[0]) + eps
        and min(a[1], b[1]) - eps <= p[1] <= max(a[1], b[1]) + eps
        and abs(_orient(a, b, p)) <= eps * max(1.0, math.hypot(b[0] - a[0], b[1] - a[1]))
    )


def _segments_intersect(
    a1: tuple[float, float],
    a2: tuple[float, float],
    b1: tuple[float, float],
    b2: tuple[float, float],
    eps: float = 1e-9,
) -> bool:
    o1 = _orient(a1, a2, b1)
    o2 = _orient(a1, a2, b2)
    o3 = _orient(b1, b2, a1)
    o4 = _orient(b1, b2, a2)
    if (o1 > eps and o2 < -eps or o1 < -eps and o2 > eps) and (
        o3 > eps and o4 < -eps or o3 < -eps and o4 > eps
    ):
        return True
    if _on_segment(a1, a2, b1, eps) or _on_segment(a1, a2, b2, eps):
        return True
    if _on_segment(b1, b2, a1, eps) or _on_segment(b1, b2, a2, eps):
        return True
    return False


def _polygon_self_intersects(pts: Sequence[tuple[float, float]]) -> bool:
    n = len(pts)
    if n < 3:
        return True
    for i in range(n):
        a1, a2 = pts[i], pts[(i + 1) % n]
        if math.hypot(a2[0] - a1[0], a2[1] - a1[1]) <= 1e-9:
            return True
        for j in range(i + 1, n):
            if j == i or (j + 1) % n == i or (i + 1) % n == j:
                continue
            b1, b2 = pts[j], pts[(j + 1) % n]
            if _segments_intersect(a1, a2, b1, b2):
                return True
    return False


def point_in_polygon(pt: tuple[float, float], poly: Sequence[tuple[float, float]], eps: float = 1e-9) -> bool:
    """Inclusive point-in-polygon check (boundary counts as inside)."""
    x, y = pt
    n = len(poly)
    for i in range(n):
        if _on_segment(poly[i], poly[(i + 1) % n], pt, eps):
            return True
    inside = False
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        intersects = ((yi > y) != (yj > y)) and (x < (xj - xi) * (y - yi) / (yj - yi + 1e-30) + xi)
        if intersects:
            inside = not inside
        j = i
    return inside


def segment_intersects_polygon(
    p1: tuple[float, float],
    p2: tuple[float, float],
    poly: Sequence[tuple[float, float]],
) -> bool:
    if point_in_polygon(p1, poly) or point_in_polygon(p2, poly):
        return True
    mid = ((p1[0] + p2[0]) * 0.5, (p1[1] + p2[1]) * 0.5)
    if point_in_polygon(mid, poly):
        return True
    n = len(poly)
    for i in range(n):
        if _segments_intersect(p1, p2, poly[i], poly[(i + 1) % n]):
            return True
    return False


def validate_semantic_map(data: Any) -> ValidationSummary:
    """Validate a parsed L0-L6 semantic map object against schema + geometric safety invariants."""
    errors: list[Finding] = []
    warnings: list[Finding] = []
    zone_counts: dict[str, int] = {zt: 0 for zt in sorted(VALID_ZONE_TYPES)}

    def err(code: str, path: str, msg: str) -> None:
        errors.append(Finding(code=code, severity="error", path=path, message=msg))

    def warn(code: str, path: str, msg: str) -> None:
        warnings.append(Finding(code=code, severity="warning", path=path, message=msg))

    if not isinstance(data, dict):
        err("ROOT_NOT_OBJECT", "$", "Top-level semantic map must be a JSON object")
        return ValidationSummary(
            map_id="invalid",
            schema_version="unknown",
            passed=False,
            cad_residual_mm=None,
            zone_counts=zone_counts,
            anchor_count=0,
            edge_count=0,
            entity_count=0,
            reachable_anchors_from_dock=None,
            error_count=len(errors),
            warning_count=0,
            errors=tuple(errors),
            warnings=(),
        )

    # Top-level additionalProperties: false
    extra = sorted(set(data.keys()) - VALID_TOP_KEYS)
    if extra:
        err("ADDITIONAL_PROPERTIES", "$", f"Unexpected top-level keys: {extra}")

    sv = data.get("schema_version")
    if sv != SCHEMA_VERSION:
        err("SCHEMA_VERSION_MISMATCH", "$.schema_version", f"Expected '{SCHEMA_VERSION}', got {sv!r}")

    map_id = data.get("map_id")
    if not isinstance(map_id, str) or not MAP_ID_RE.match(map_id):
        err("INVALID_MAP_ID", "$.map_id", "map_id must match ^[a-z0-9][a-z0-9_-]{1,63}$")
        map_id_str = "invalid"
    else:
        map_id_str = map_id

    if "floor_label" in data:
        fl = data["floor_label"]
        if not isinstance(fl, str) or not (1 <= len(fl) <= 64):
            err("INVALID_FLOOR_LABEL", "$.floor_label", "floor_label must be a string of length 1..64")

    coord_frame = data.get("coordinate_frame")
    if coord_frame not in VALID_FRAMES:
        err("INVALID_COORDINATE_FRAME", "$.coordinate_frame", f"Must be one of {sorted(VALID_FRAMES)}")

    cad_residual_mm: float | None = None
    if "cad_prior" in data:
        cad = data["cad_prior"]
        if not isinstance(cad, dict):
            err("INVALID_CAD_PRIOR", "$.cad_prior", "cad_prior must be an object")
        else:
            if not isinstance(cad.get("enabled"), bool):
                err("INVALID_CAD_ENABLED", "$.cad_prior.enabled", "enabled must be a boolean")
            if "source_format" in cad and cad["source_format"] not in VALID_CAD_FORMATS:
                err("INVALID_CAD_FORMAT", "$.cad_prior.source_format", f"Must be one of {sorted(VALID_CAD_FORMATS)}")
            res_mm = cad.get("registration_residual_mm")
            if not _is_finite_number(res_mm) or not (0.0 <= float(res_mm) <= 50.0):
                err("INVALID_CAD_RESIDUAL", "$.cad_prior.registration_residual_mm", "Must be in [0.0, 50.0] mm")
            else:
                cad_residual_mm = float(res_mm)
                if cad.get("enabled") and cad_residual_mm > 10.0:
                    warn("CAD_RESIDUAL_HIGH", "$.cad_prior.registration_residual_mm", f"CAD residual {cad_residual_mm:.2f} mm exceeds recommended 10.0 mm precision target")

    # fleet_sync
    fs = data.get("fleet_sync")
    if not isinstance(fs, dict):
        err("MISSING_FLEET_SYNC", "$.fleet_sync", "fleet_sync object is required")
    else:
        rev = fs.get("revision")
        if isinstance(rev, bool) or not isinstance(rev, int) or rev < 1:
            err("INVALID_FLEET_REVISION", "$.fleet_sync.revision", "revision must be an integer >= 1")
        sha_m = fs.get("sha256_manifest")
        if not isinstance(sha_m, str) or not SHA256_RE.match(sha_m):
            err("INVALID_SHA256_MANIFEST", "$.fleet_sync.sha256_manifest", "sha256_manifest must be 64 lowercase hex chars")

    # layers
    layers = data.get("layers")
    prohibited_polys: list[tuple[str, list[tuple[float, float]]]] = []
    dock_polys: list[list[tuple[float, float]]] = []
    anchors_xy: dict[str, tuple[float, float]] = {}
    edge_count = 0
    entity_count = 0
    adj: dict[str, set[str]] = collections.defaultdict(set)

    if not isinstance(layers, dict):
        err("MISSING_LAYERS", "$.layers", "layers object is required")
    else:
        req_layers = [
            "L0_metric",
            "L1_traversability",
            "L2_safety_geofences",
            "L3_topology",
            "L4_named_anchors",
            "L5_semantic_entities",
            "L6_episodic_kb",
        ]
        for lname in req_layers:
            if lname not in layers:
                err("MISSING_LAYER", f"$.layers.{lname}", f"Required layer '{lname}' is missing")

        # L0_metric
        l0 = layers.get("L0_metric")
        if isinstance(l0, dict):
            if l0.get("pointcloud_format") not in VALID_PC_FORMATS:
                err("INVALID_L0_FORMAT", "$.layers.L0_metric.pointcloud_format", f"Must be one of {sorted(VALID_PC_FORMATS)}")
            vr = l0.get("voxel_resolution_m")
            if not _is_finite_number(vr) or not (0.0 < float(vr) <= 0.5):
                err("INVALID_L0_VOXEL", "$.layers.L0_metric.voxel_resolution_m", "Must be in (0.0, 0.5] m")
            if "odometry_source" in l0 and l0["odometry_source"] not in VALID_ODOM_SOURCES:
                err("INVALID_L0_ODOM", "$.layers.L0_metric.odometry_source", f"Must be one of {sorted(VALID_ODOM_SOURCES)}")
        elif "L0_metric" in layers:
            err("INVALID_L0_TYPE", "$.layers.L0_metric", "L0_metric must be an object")

        # L1_traversability
        l1 = layers.get("L1_traversability")
        if isinstance(l1, dict):
            gr = l1.get("grid_resolution_m")
            if not _is_finite_number(gr) or not (0.0 < float(gr) <= 0.5):
                err("INVALID_L1_GRID", "$.layers.L1_traversability.grid_resolution_m", "Must be in (0.0, 0.5] m")
            ms = l1.get("max_slope_deg")
            if not _is_finite_number(ms) or not (0.0 <= float(ms) <= 45.0):
                err("INVALID_L1_SLOPE", "$.layers.L1_traversability.max_slope_deg", "Must be in [0.0, 45.0] deg")
        elif "L1_traversability" in layers:
            err("INVALID_L1_TYPE", "$.layers.L1_traversability", "L1_traversability must be an object")

        # L2_safety_geofences
        l2 = layers.get("L2_safety_geofences")
        if isinstance(l2, list):
            seen_zones: set[str] = set()
            for idx, z in enumerate(l2):
                zpath = f"$.layers.L2_safety_geofences[{idx}]"
                if not isinstance(z, dict):
                    err("INVALID_ZONE_OBJECT", zpath, "Geofence item must be an object")
                    continue
                zid = z.get("zone_id")
                if not isinstance(zid, str) or not zid.strip():
                    err("INVALID_ZONE_ID", f"{zpath}.zone_id", "zone_id must be a non-empty string")
                elif zid in seen_zones:
                    err("DUPLICATE_ZONE_ID", f"{zpath}.zone_id", f"Duplicate zone_id '{zid}'")
                else:
                    seen_zones.add(zid)

                ztype = z.get("zone_type")
                if ztype not in VALID_ZONE_TYPES:
                    err("INVALID_ZONE_TYPE", f"{zpath}.zone_type", f"Must be one of {sorted(VALID_ZONE_TYPES)}")
                else:
                    zone_counts[ztype] += 1

                if "max_speed_mps" in z:
                    sp = z["max_speed_mps"]
                    if not _is_finite_number(sp) or not (0.0 <= float(sp) <= 3.0):
                        err("INVALID_ZONE_SPEED", f"{zpath}.max_speed_mps", "Must be in [0.0, 3.0] m/s")
                elif ztype == "slow_speed":
                    warn("SLOW_ZONE_MISSING_SPEED", zpath, f"slow_speed zone '{zid}' has no explicit max_speed_mps")

                raw_poly = z.get("polygon_xy_m")
                if not isinstance(raw_poly, list) or len(raw_poly) < 3:
                    err("INVALID_ZONE_POLYGON", f"{zpath}.polygon_xy_m", "polygon_xy_m requires at least 3 [x, y] vertices")
                    continue
                pts: list[tuple[float, float]] = []
                poly_ok = True
                for pidx, pair in enumerate(raw_poly):
                    if (
                        not isinstance(pair, list)
                        or len(pair) != 2
                        or not _is_finite_number(pair[0])
                        or not _is_finite_number(pair[1])
                        or abs(float(pair[0])) > MAX_COORD_ABS_M
                        or abs(float(pair[1])) > MAX_COORD_ABS_M
                    ):
                        err("INVALID_POLYGON_VERTEX", f"{zpath}.polygon_xy_m[{pidx}]", "Vertex must be finite [x, y] within bounds")
                        poly_ok = False
                        break
                    pts.append((float(pair[0]), float(pair[1])))
                if poly_ok:
                    if _polygon_self_intersects(pts):
                        err("SELF_INTERSECTING_POLYGON", f"{zpath}.polygon_xy_m", f"Polygon '{zid}' is self-intersecting or has repeated consecutive vertices")
                    elif _polygon_area_2d(pts) <= 1e-6:
                        err("DEGENERATE_POLYGON", f"{zpath}.polygon_xy_m", f"Polygon '{zid}' has zero area")
                    else:
                        if ztype == "prohibited":
                            prohibited_polys.append((str(zid), pts))
                        elif ztype == "charging_dock":
                            dock_polys.append(pts)
        elif "L2_safety_geofences" in layers:
            err("INVALID_L2_TYPE", "$.layers.L2_safety_geofences", "L2_safety_geofences must be a list")

        # L4_named_anchors (parsed before L3 edges for referential checks)
        l4 = layers.get("L4_named_anchors")
        if isinstance(l4, list):
            for idx, anc in enumerate(l4):
                apath = f"$.layers.L4_named_anchors[{idx}]"
                if not isinstance(anc, dict):
                    err("INVALID_ANCHOR_OBJECT", apath, "Anchor must be an object")
                    continue
                aid = anc.get("anchor_id")
                if not isinstance(aid, str) or not aid.strip():
                    err("INVALID_ANCHOR_ID", f"{apath}.anchor_id", "anchor_id must be a non-empty string")
                    continue
                if aid in anchors_xy:
                    err("DUPLICATE_ANCHOR_ID", f"{apath}.anchor_id", f"Duplicate anchor_id '{aid}'")
                    continue
                pose = anc.get("pose_xy_yaw")
                if (
                    not isinstance(pose, list)
                    or len(pose) != 3
                    or not all(_is_finite_number(v) for v in pose)
                    or abs(float(pose[0])) > MAX_COORD_ABS_M
                    or abs(float(pose[1])) > MAX_COORD_ABS_M
                ):
                    err("INVALID_ANCHOR_POSE", f"{apath}.pose_xy_yaw", "pose_xy_yaw must be 3 finite numbers [x, y, yaw_rad]")
                    continue
                xy = (float(pose[0]), float(pose[1]))
                anchors_xy[aid] = xy
                for zid, poly in prohibited_polys:
                    if point_in_polygon(xy, poly):
                        err(
                            "ANCHOR_IN_PROHIBITED_ZONE",
                            apath,
                            f"Anchor '{aid}' at ({xy[0]:.2f}, {xy[1]:.2f}) falls inside prohibited zone '{zid}'",
                        )
        elif "L4_named_anchors" in layers:
            err("INVALID_L4_TYPE", "$.layers.L4_named_anchors", "L4_named_anchors must be a list")

        # L3_topology
        l3 = layers.get("L3_topology")
        if isinstance(l3, dict):
            if l3.get("lane_rule") not in VALID_LANE_RULES:
                err("INVALID_L3_LANE_RULE", "$.layers.L3_topology.lane_rule", f"Must be one of {sorted(VALID_LANE_RULES)}")
            edges = l3.get("edges")
            if not isinstance(edges, list):
                err("INVALID_L3_EDGES", "$.layers.L3_topology.edges", "edges must be a list")
            else:
                edge_count = len(edges)
                for idx, e in enumerate(edges):
                    epath = f"$.layers.L3_topology.edges[{idx}]"
                    if not isinstance(e, dict):
                        err("INVALID_EDGE_OBJECT", epath, "Edge must be an object")
                        continue
                    fa = e.get("from_anchor")
                    ta = e.get("to_anchor")
                    bidir = e.get("bidirectional")
                    if not isinstance(fa, str) or not fa.strip():
                        err("INVALID_EDGE_FROM", f"{epath}.from_anchor", "from_anchor must be a non-empty string")
                        continue
                    if not isinstance(ta, str) or not ta.strip():
                        err("INVALID_EDGE_TO", f"{epath}.to_anchor", "to_anchor must be a non-empty string")
                        continue
                    if not isinstance(bidir, bool):
                        err("INVALID_EDGE_BIDIR", f"{epath}.bidirectional", "bidirectional must be a boolean")
                    if fa == ta:
                        err("SELF_LOOP_EDGE", epath, f"Edge '{fa}->{ta}' cannot be a self-loop")
                        continue
                    if fa not in anchors_xy:
                        err("DANGLING_EDGE_ANCHOR", f"{epath}.from_anchor", f"from_anchor '{fa}' is not defined in L4_named_anchors")
                    if ta not in anchors_xy:
                        err("DANGLING_EDGE_ANCHOR", f"{epath}.to_anchor", f"to_anchor '{ta}' is not defined in L4_named_anchors")
                    if fa in anchors_xy and ta in anchors_xy:
                        adj[fa].add(ta)
                        if bidir is True:
                            adj[ta].add(fa)
                        for zid, poly in prohibited_polys:
                            if segment_intersects_polygon(anchors_xy[fa], anchors_xy[ta], poly):
                                err(
                                    "EDGE_CROSSES_PROHIBITED_ZONE",
                                    epath,
                                    f"Topology edge '{fa}->{ta}' intersects prohibited zone '{zid}'",
                                )
        elif "L3_topology" in layers:
            err("INVALID_L3_TYPE", "$.layers.L3_topology", "L3_topology must be an object")

        # L5_semantic_entities
        l5 = layers.get("L5_semantic_entities")
        if isinstance(l5, list):
            entity_count = len(l5)
            seen_ent: set[str] = set()
            for idx, ent in enumerate(l5):
                epath = f"$.layers.L5_semantic_entities[{idx}]"
                if not isinstance(ent, dict):
                    err("INVALID_ENTITY_OBJECT", epath, "Entity must be an object")
                    continue
                eid = ent.get("entity_id")
                if not isinstance(eid, str) or not eid.strip():
                    err("INVALID_ENTITY_ID", f"{epath}.entity_id", "entity_id must be a non-empty string")
                elif eid in seen_ent:
                    err("DUPLICATE_ENTITY_ID", f"{epath}.entity_id", f"Duplicate entity_id '{eid}'")
                else:
                    seen_ent.add(eid)
                if not isinstance(ent.get("label"), str) or not ent["label"].strip():
                    err("INVALID_ENTITY_LABEL", f"{epath}.label", "label must be a non-empty string")
                ctr = ent.get("bbox_center_xyz_m")
                if not isinstance(ctr, list) or len(ctr) != 3 or not all(_is_finite_number(v) for v in ctr):
                    err("INVALID_ENTITY_CENTER", f"{epath}.bbox_center_xyz_m", "bbox_center_xyz_m must be 3 finite numbers")
                sz = ent.get("bbox_size_xyz_m")
                if not isinstance(sz, list) or len(sz) != 3 or not all(_is_finite_number(v) and float(v) > 0.0 for v in sz):
                    err("INVALID_ENTITY_SIZE", f"{epath}.bbox_size_xyz_m", "bbox_size_xyz_m must be 3 strictly positive numbers")
                if "linked_kb_doc_ids" in ent:
                    docs = ent["linked_kb_doc_ids"]
                    if not isinstance(docs, list) or not all(isinstance(d, str) and d.strip() for d in docs):
                        err("INVALID_ENTITY_KB_DOCS", f"{epath}.linked_kb_doc_ids", "linked_kb_doc_ids must be a list of non-empty strings")
        elif "L5_semantic_entities" in layers:
            err("INVALID_L5_TYPE", "$.layers.L5_semantic_entities", "L5_semantic_entities must be a list")

        # L6_episodic_kb
        l6 = layers.get("L6_episodic_kb")
        if isinstance(l6, dict):
            hz = l6.get("dynamic_obstacle_hz")
            if not _is_finite_number(hz) or not (1.0 <= float(hz) <= 100.0):
                err("INVALID_L6_HZ", "$.layers.L6_episodic_kb.dynamic_obstacle_hz", "Must be in [1.0, 100.0] Hz")
            srcs = l6.get("rag_sources")
            if not isinstance(srcs, list) or not all(s in VALID_RAG_SOURCES for s in srcs):
                err("INVALID_L6_RAG_SOURCES", "$.layers.L6_episodic_kb.rag_sources", f"All items must be in {sorted(VALID_RAG_SOURCES)}")
        elif "L6_episodic_kb" in layers:
            err("INVALID_L6_TYPE", "$.layers.L6_episodic_kb", "L6_episodic_kb must be an object")

    # Compute reachability from a charging dock anchor (if any anchor is inside a charging_dock zone or named *dock*)
    reachable_count: int | None = None
    if anchors_xy:
        start_anchors = [
            aid
            for aid, xy in anchors_xy.items()
            if any(point_in_polygon(xy, dp) for dp in dock_polys) or "dock" in aid.lower()
        ]
        if start_anchors:
            visited: set[str] = set()
            q = collections.deque(start_anchors)
            while q:
                cur = q.popleft()
                if cur in visited:
                    continue
                visited.add(cur)
                for nxt in adj.get(cur, ()):
                    if nxt not in visited:
                        q.append(nxt)
            reachable_count = len(visited)
            if reachable_count < len(anchors_xy):
                unreachable = sorted(set(anchors_xy.keys()) - visited)
                warn(
                    "DISCONNECTED_TOPOLOGY_ANCHORS",
                    "$.layers.L3_topology",
                    f"Anchors unreachable from charging dock: {unreachable}",
                )

    return ValidationSummary(
        map_id=map_id_str,
        schema_version=str(sv) if isinstance(sv, str) else "invalid",
        passed=len(errors) == 0,
        cad_residual_mm=cad_residual_mm,
        zone_counts=zone_counts,
        anchor_count=len(anchors_xy),
        edge_count=edge_count,
        entity_count=entity_count,
        reachable_anchors_from_dock=reachable_count,
        error_count=len(errors),
        warning_count=len(warnings),
        errors=tuple(errors),
        warnings=tuple(warnings),
    )


def render_semantic_map_html(data: dict[str, Any], summary: ValidationSummary) -> str:
    """Generate a self-contained zero-CDN interactive 2D / 2.5D Isometric HTML5 Canvas map viewer."""
    safe_payload = json.dumps({"map": data, "summary": summary.to_dict()}, ensure_ascii=True).replace("</", "<\\/")
    title_txt = html.escape(f"GUMA L0-L6 Semantic Map — {summary.map_id}")
    status_badge = "PASS" if summary.passed else "FAIL"
    status_color = "#10b981" if summary.passed else "#ef4444"
    cad_txt = f"{summary.cad_residual_mm:.2f} mm" if summary.cad_residual_mm is not None else "n/a"

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title_txt}</title>
<style>
  :root {{ --bg:#0b1120; --panel:#111827; --border:#1f2937; --text:#e5e7eb; --muted:#9ca3af; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; font-family:ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif; background:var(--bg); color:var(--text); display:flex; height:100vh; overflow:hidden; }}
  #sidebar {{ width:320px; background:var(--panel); border-right:1px solid var(--border); padding:16px; overflow-y:auto; display:flex; flex-direction:column; gap:12px; }}
  h1 {{ font-size:16px; margin:0; letter-spacing:0.2px; }}
  .badge {{ display:inline-block; padding:2px 8px; border-radius:4px; font-size:12px; font-weight:700; color:#fff; background:{status_color}; }}
  .card {{ background:#0f172a; border:1px solid var(--border); border-radius:8px; padding:10px 12px; font-size:13px; }}
  .row {{ display:flex; justify-content:space-between; margin:4px 0; color:var(--muted); }}
  .row strong {{ color:var(--text); }}
  label.toggle {{ display:flex; align-items:center; gap:8px; font-size:13px; margin:5px 0; cursor:pointer; }}
  .btn-group {{ display:flex; gap:8px; }}
  button {{ flex:1; background:#1e293b; color:var(--text); border:1px solid #334155; border-radius:6px; padding:7px 10px; cursor:pointer; font-size:12px; font-weight:600; }}
  button.active {{ background:#2563eb; border-color:#3b82f6; color:#fff; }}
  #stage {{ flex:1; position:relative; }}
  canvas {{ width:100%; height:100%; display:block; }}
  #tooltip {{ position:absolute; pointer-events:none; background:rgba(15,23,42,0.94); border:1px solid #334155; padding:8px 10px; border-radius:6px; font-size:12px; color:#f8fafc; display:none; max-width:260px; }}
  .legend {{ display:grid; grid-template-columns:1fr 1fr; gap:6px; font-size:12px; color:var(--muted); }}
  .dot {{ display:inline-block; width:10px; height:10px; border-radius:2px; margin-right:6px; vertical-align:middle; }}
</style>
</head>
<body>
<aside id="sidebar">
  <div>
    <h1>{title_txt}</h1>
    <div style="margin-top:6px"><span class="badge">{status_badge}</span> <span style="font-size:12px;color:var(--muted)">{html.escape(summary.schema_version)}</span></div>
  </div>
  <div class="btn-group">
    <button id="btn2d" class="active" type="button">2D Top-Down</button>
    <button id="btn3d" type="button">2.5D Isometric</button>
  </div>
  <div class="card">
    <div class="row"><span>CAD Residual</span><strong>{html.escape(cad_txt)}</strong></div>
    <div class="row"><span>L2 Geofences</span><strong>{sum(summary.zone_counts.values())}</strong></div>
    <div class="row"><span>L3 Topology Edges</span><strong>{summary.edge_count}</strong></div>
    <div class="row"><span>L4 Named Anchors</span><strong>{summary.anchor_count}</strong></div>
    <div class="row"><span>L5 3D Entities</span><strong>{summary.entity_count}</strong></div>
    <div class="row"><span>Errors / Warnings</span><strong>{summary.error_count} / {summary.warning_count}</strong></div>
  </div>
  <div class="card">
    <div style="font-weight:600;margin-bottom:6px">Layer Visibility</div>
    <label class="toggle"><input type="checkbox" id="chkL1" checked> L1 Traversability Grid</label>
    <label class="toggle"><input type="checkbox" id="chkL2" checked> L2 5-Zone Safety Geofences</label>
    <label class="toggle"><input type="checkbox" id="chkL3" checked> L3 Topology Graph</label>
    <label class="toggle"><input type="checkbox" id="chkL4" checked> L4 Named Anchors</label>
    <label class="toggle"><input type="checkbox" id="chkL5" checked> L5 3D Semantic Entities</label>
  </div>
  <div class="card">
    <div style="font-weight:600;margin-bottom:6px">L2 Geofence Legend</div>
    <div class="legend">
      <div><span class="dot" style="background:#ef4444"></span>Prohibited</div>
      <div><span class="dot" style="background:#f59e0b"></span>Slow Speed</div>
      <div><span class="dot" style="background:#14b8a6"></span>Corridor</div>
      <div><span class="dot" style="background:#22c55e"></span>Charging Dock</div>
      <div><span class="dot" style="background:#a855f7"></span>Stage Envelope</div>
      <div><span class="dot" style="background:#38bdf8"></span>L5 3D Entity</div>
    </div>
  </div>
</aside>
<main id="stage">
  <canvas id="mapCanvas"></canvas>
  <div id="tooltip"></div>
</main>
<script>
const DATA = {safe_payload};
const canvas = document.getElementById("mapCanvas");
const ctx = canvas.getContext("2d");
const tooltip = document.getElementById("tooltip");
let mode = "2d";

const ZONE_STYLE = {{
  prohibited: {{ fill: "rgba(239,68,68,0.28)", stroke: "#ef4444" }},
  slow_speed: {{ fill: "rgba(245,158,11,0.22)", stroke: "#f59e0b" }},
  navigable_corridor: {{ fill: "rgba(20,184,166,0.16)", stroke: "#14b8a6" }},
  charging_dock: {{ fill: "rgba(34,197,94,0.26)", stroke: "#22c55e" }},
  stage_envelope: {{ fill: "rgba(168,85,247,0.20)", stroke: "#a855f7" }}
}};

const layers = (DATA.map && DATA.map.layers) || {{}};
const zones = layers.L2_safety_geofences || [];
const anchors = layers.L4_named_anchors || [];
const edges = (layers.L3_topology && layers.L3_topology.edges) || [];
const entities = layers.L5_semantic_entities || [];

let minX = Infinity, maxX = -Infinity, minY = Infinity, maxY = -Infinity;
function accPt(x, y) {{
  if (x < minX) minX = x; if (x > maxX) maxX = x;
  if (y < minY) minY = y; if (y > maxY) maxY = y;
}}
zones.forEach(z => (z.polygon_xy_m || []).forEach(p => accPt(p[0], p[1])));
anchors.forEach(a => accPt(a.pose_xy_yaw[0], a.pose_xy_yaw[1]));
entities.forEach(e => {{
  const c = e.bbox_center_xyz_m, s = e.bbox_size_xyz_m;
  accPt(c[0] - s[0]/2, c[1] - s[1]/2);
  accPt(c[0] + s[0]/2, c[1] + s[1]/2);
}});
if (!isFinite(minX)) {{ minX = -5; maxX = 5; minY = -5; maxY = 5; }}
const pad = 2.5; minX -= pad; maxX += pad; minY -= pad; maxY += pad;
const cx0 = (minX + maxX) * 0.5, cy0 = (minY + maxY) * 0.5;

function project(x, y, z) {{
  const w = canvas.width, h = canvas.height;
  const spanX = Math.max(1, maxX - minX), spanY = Math.max(1, maxY - minY);
  if (mode === "2d") {{
    const sc = Math.min((w - 80) / spanX, (h - 80) / spanY);
    return [w * 0.5 + (x - cx0) * sc, h * 0.5 - (y - cy0) * sc];
  }}
  const dx = x - cx0, dy = y - cy0;
  const isoX = (dx - dy) * 0.866;
  const isoY = (dx + dy) * 0.45 - (z || 0) * 0.95;
  const sc = Math.min(w / (spanX + spanY), h / ((spanX + spanY) * 0.65)) * 0.82;
  return [w * 0.5 + isoX * sc, h * 0.56 + isoY * sc];
}}

let hitTargets = [];
function draw() {{
  const dpr = window.devicePixelRatio || 1;
  const rect = canvas.getBoundingClientRect();
  canvas.width = Math.max(300, Math.floor(rect.width * dpr));
  canvas.height = Math.max(300, Math.floor(rect.height * dpr));
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.clearRect(0, 0, canvas.width, canvas.height);
  hitTargets = [];

  if (document.getElementById("chkL1").checked) {{
    ctx.strokeStyle = "rgba(148,163,184,0.12)";
    ctx.lineWidth = 1;
    for (let gx = Math.floor(minX); gx <= Math.ceil(maxX); gx += 2) {{
      const p1 = project(gx, minY, 0), p2 = project(gx, maxY, 0);
      ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
    }}
    for (let gy = Math.floor(minY); gy <= Math.ceil(maxY); gy += 2) {{
      const p1 = project(minX, gy, 0), p2 = project(maxX, gy, 0);
      ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
    }}
  }}

  if (document.getElementById("chkL2").checked) {{
    zones.forEach(z => {{
      const st = ZONE_STYLE[z.zone_type] || {{ fill: "rgba(148,163,184,0.2)", stroke: "#94a3b8" }};
      const pts = (z.polygon_xy_m || []).map(p => project(p[0], p[1], 0));
      if (pts.length < 3) return;
      ctx.beginPath();
      ctx.moveTo(pts[0][0], pts[0][1]);
      for (let i = 1; i < pts.length; i++) ctx.lineTo(pts[i][0], pts[i][1]);
      ctx.closePath();
      ctx.fillStyle = st.fill; ctx.fill();
      ctx.strokeStyle = st.stroke; ctx.lineWidth = 2; ctx.stroke();
      const mid = pts.reduce((a, b) => [a[0]+b[0], a[1]+b[1]], [0, 0]).map(v => v / pts.length);
      ctx.fillStyle = "#e2e8f0"; ctx.font = "12px sans-serif"; ctx.fillText(z.zone_id, mid[0] - 28, mid[1]);
    }});
  }}

  const ancMap = {{}};
  anchors.forEach(a => {{ ancMap[a.anchor_id] = a; }});

  if (document.getElementById("chkL3").checked) {{
    edges.forEach(e => {{
      const a1 = ancMap[e.from_anchor], a2 = ancMap[e.to_anchor];
      if (!a1 || !a2) return;
      const p1 = project(a1.pose_xy_yaw[0], a1.pose_xy_yaw[1], 0.05);
      const p2 = project(a2.pose_xy_yaw[0], a2.pose_xy_yaw[1], 0.05);
      ctx.strokeStyle = e.bidirectional ? "#60a5fa" : "#f472b6";
      ctx.lineWidth = 2.2;
      ctx.beginPath(); ctx.moveTo(p1[0], p1[1]); ctx.lineTo(p2[0], p2[1]); ctx.stroke();
    }});
  }}

  if (document.getElementById("chkL5").checked) {{
    entities.forEach(ent => {{
      const c = ent.bbox_center_xyz_m, s = ent.bbox_size_xyz_m;
      const x0 = c[0]-s[0]/2, x1 = c[0]+s[0]/2, y0 = c[1]-s[1]/2, y1 = c[1]+s[1]/2;
      const z0 = Math.max(0, c[2]-s[2]/2), z1 = c[2]+s[2]/2;
      const bot = [project(x0,y0,z0), project(x1,y0,z0), project(x1,y1,z0), project(x0,y1,z0)];
      const top = [project(x0,y0,z1), project(x1,y0,z1), project(x1,y1,z1), project(x0,y1,z1)];
      ctx.fillStyle = "rgba(56,189,248,0.24)";
      ctx.strokeStyle = "#38bdf8"; ctx.lineWidth = 1.8;
      ctx.beginPath();
      ctx.moveTo(top[0][0], top[0][1]);
      for (let i = 1; i < 4; i++) ctx.lineTo(top[i][0], top[i][1]);
      ctx.closePath(); ctx.fill(); ctx.stroke();
      if (mode === "3d") {{
        for (let i = 0; i < 4; i++) {{
          ctx.beginPath(); ctx.moveTo(bot[i][0], bot[i][1]); ctx.lineTo(top[i][0], top[i][1]); ctx.stroke();
        }}
      }}
      const lbl = project(c[0], c[1], z1 + 0.15);
      ctx.fillStyle = "#7dd3fc"; ctx.font = "bold 12px sans-serif"; ctx.fillText(ent.label, lbl[0] - 24, lbl[1]);
      hitTargets.push({{ x: lbl[0], y: lbl[1], r: 22, info: `L5 Entity: ${{ent.label}} (${{ent.entity_id}})` }});
    }});
  }}

  if (document.getElementById("chkL4").checked) {{
    anchors.forEach(a => {{
      const p = project(a.pose_xy_yaw[0], a.pose_xy_yaw[1], 0.1);
      ctx.fillStyle = "#f8fafc"; ctx.strokeStyle = "#2563eb"; ctx.lineWidth = 2.5;
      ctx.beginPath(); ctx.arc(p[0], p[1], 6, 0, Math.PI * 2); ctx.fill(); ctx.stroke();
      ctx.fillStyle = "#f1f5f9"; ctx.font = "12px monospace"; ctx.fillText(a.anchor_id, p[0] + 9, p[1] + 4);
      hitTargets.push({{ x: p[0], y: p[1], r: 14, info: `L4 Anchor: ${{a.anchor_id}} [${{a.pose_xy_yaw.join(", ")}}]` }});
    }});
  }}
}}

document.getElementById("btn2d").onclick = () => {{ mode = "2d"; btn2d.classList.add("active"); btn3d.classList.remove("active"); draw(); }};
document.getElementById("btn3d").onclick = () => {{ mode = "3d"; btn3d.classList.add("active"); btn2d.classList.remove("active"); draw(); }};
["chkL1","chkL2","chkL3","chkL4","chkL5"].forEach(id => document.getElementById(id).onchange = draw);
window.addEventListener("resize", draw);
canvas.addEventListener("mousemove", ev => {{
  const rect = canvas.getBoundingClientRect();
  const dpr = window.devicePixelRatio || 1;
  const mx = (ev.clientX - rect.left) * dpr, my = (ev.clientY - rect.top) * dpr;
  const hit = hitTargets.find(t => Math.hypot(t.x - mx, t.y - my) <= t.r * dpr);
  if (hit) {{
    tooltip.style.display = "block";
    tooltip.style.left = (ev.clientX - rect.left + 12) + "px";
    tooltip.style.top = (ev.clientY - rect.top + 12) + "px";
    tooltip.textContent = hit.info;
  }} else {{
    tooltip.style.display = "none";
  }}
}});
draw();
</script>
</body>
</html>
"""


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validate_semantic_map.py",
        description="Validate a GUMA L0-L6 3D Semantic Map JSON file and optionally export an interactive 2D/2.5D HTML viewer.",
    )
    parser.add_argument("map_json", help="Path to an L0-L6 semantic map JSON file.")
    parser.add_argument(
        "--export-html",
        default=None,
        help="Optional output path for a standalone zero-CDN interactive HTML5 map visualization report.",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:
        return exc.code if isinstance(exc.code, int) else 2

    path = Path(args.map_json)
    try:
        raw = path.read_text(encoding="utf-8")
        parsed = strict_json_loads(raw)
    except (OSError, UnicodeDecodeError, StrictJSONError) as exc:
        print(json.dumps({"error": "input_error", "detail": str(exc)}, indent=2))
        return 2

    summary = validate_semantic_map(parsed)
    if args.export_html and isinstance(parsed, dict):
        out_path = Path(args.export_html)
        out_path.write_text(render_semantic_map_html(parsed, summary), encoding="utf-8")

    print(json.dumps(summary.to_dict(), indent=2, ensure_ascii=False, allow_nan=False))
    return 0 if summary.passed else 1


if __name__ == "__main__":
    sys.exit(main())
