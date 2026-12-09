"""Comprehensive unit/pytest suite for tools/validate_semantic_map.py (18 tests)."""

from __future__ import annotations

import copy
import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = REPO_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import validate_semantic_map as vsm  # noqa: E402

SAMPLE_MAP = REPO_ROOT / "examples" / "sample_showroom_l0_l6.json"


def _load_sample() -> dict:
    return json.loads(SAMPLE_MAP.read_text(encoding="utf-8"))


class TestValidateSemanticMap(unittest.TestCase):
    def test_01_sample_showroom_map_passes_all_invariants(self) -> None:
        data = _load_sample()
        res = vsm.validate_semantic_map(data)
        self.assertTrue(res.passed, f"Unexpected errors: {res.errors}")
        self.assertEqual(res.error_count, 0)
        self.assertEqual(res.warning_count, 0)
        self.assertEqual(res.cad_residual_mm, 3.4)
        self.assertEqual(res.anchor_count, 6)
        self.assertEqual(res.edge_count, 6)
        self.assertEqual(res.entity_count, 4)
        self.assertEqual(res.reachable_anchors_from_dock, 6)

    def test_02_rejects_wrong_schema_version(self) -> None:
        d = _load_sample()
        d["schema_version"] = "guma_l0_l6_semantic_map/9.9"
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("SCHEMA_VERSION_MISMATCH", {e.code for e in res.errors})

    def test_03_rejects_additional_top_level_properties(self) -> None:
        d = _load_sample()
        d["unexpected_extra_key"] = True
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("ADDITIONAL_PROPERTIES", {e.code for e in res.errors})

    def test_04_rejects_invalid_map_id_pattern(self) -> None:
        d = _load_sample()
        d["map_id"] = "INVALID MAP ID!"
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("INVALID_MAP_ID", {e.code for e in res.errors})

    def test_05_rejects_cad_residual_out_of_range(self) -> None:
        d = _load_sample()
        d["cad_prior"]["registration_residual_mm"] = 75.0
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("INVALID_CAD_RESIDUAL", {e.code for e in res.errors})

    def test_06_warns_on_high_but_valid_cad_residual(self) -> None:
        d = _load_sample()
        d["cad_prior"]["registration_residual_mm"] = 18.5
        res = vsm.validate_semantic_map(d)
        self.assertTrue(res.passed)
        self.assertIn("CAD_RESIDUAL_HIGH", {w.code for w in res.warnings})

    def test_07_rejects_self_intersecting_geofence_polygon(self) -> None:
        d = _load_sample()
        # Bowtie self-intersecting polygon
        d["layers"]["L2_safety_geofences"][0]["polygon_xy_m"] = [
            [10.0, 9.0],
            [16.0, 14.0],
            [16.0, 9.0],
            [10.0, 14.0],
        ]
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("SELF_INTERSECTING_POLYGON", {e.code for e in res.errors})

    def test_08_rejects_zero_area_collinear_polygon(self) -> None:
        d = _load_sample()
        d["layers"]["L2_safety_geofences"][0]["polygon_xy_m"] = [
            [10.0, 9.0],
            [13.0, 9.0],
            [16.0, 9.0],
        ]
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("DEGENERATE_POLYGON", {e.code for e in res.errors})

    def test_09_rejects_anchor_placed_inside_prohibited_zone(self) -> None:
        d = _load_sample()
        d["layers"]["L4_named_anchors"].append({
            "anchor_id": "unsafe_drop_point",
            "pose_xy_yaw": [13.0, 11.5, 0.0],
        })
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("ANCHOR_IN_PROHIBITED_ZONE", {e.code for e in res.errors})

    def test_10_rejects_topology_edge_crossing_prohibited_zone(self) -> None:
        d = _load_sample()
        # Direct edge from booth_dexhand_lab (6.5, 12.0) to stage_g1_demo (20.5, 12.5) cuts across [10..16, 9..14]
        d["layers"]["L3_topology"]["edges"].append({
            "from_anchor": "booth_dexhand_lab",
            "to_anchor": "stage_g1_demo",
            "bidirectional": True,
        })
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("EDGE_CROSSES_PROHIBITED_ZONE", {e.code for e in res.errors})

    def test_11_rejects_dangling_topology_anchor(self) -> None:
        d = _load_sample()
        d["layers"]["L3_topology"]["edges"].append({
            "from_anchor": "dock_01",
            "to_anchor": "ghost_anchor",
            "bidirectional": True,
        })
        res = vsm.validate_semantic_map(d)
        self.assertFalse(res.passed)
        self.assertIn("DANGLING_EDGE_ANCHOR", {e.code for e in res.errors})

    def test_12_warns_on_disconnected_anchor_unreachable_from_dock(self) -> None:
        d = _load_sample()
        d["layers"]["L4_named_anchors"].append({
            "anchor_id": "isolated_corner",
            "pose_xy_yaw": [21.0, 2.0, 0.0],
        })
        res = vsm.validate_semantic_map(d)
        self.assertTrue(res.passed)
        self.assertIn("DISCONNECTED_TOPOLOGY_ANCHORS", {w.code for w in res.warnings})

    def test_13_rejects_duplicate_zone_anchor_and_entity_ids(self) -> None:
        d = _load_sample()
        d["layers"]["L2_safety_geofences"].append(copy.deepcopy(d["layers"]["L2_safety_geofences"][0]))
        d["layers"]["L4_named_anchors"].append(copy.deepcopy(d["layers"]["L4_named_anchors"][0]))
        d["layers"]["L5_semantic_entities"].append(copy.deepcopy(d["layers"]["L5_semantic_entities"][0]))
        res = vsm.validate_semantic_map(d)
        codes = {e.code for e in res.errors}
        self.assertIn("DUPLICATE_ZONE_ID", codes)
        self.assertIn("DUPLICATE_ANCHOR_ID", codes)
        self.assertIn("DUPLICATE_ENTITY_ID", codes)

    def test_14_rejects_nonpositive_l5_bbox_size_and_bad_l6_hz(self) -> None:
        d = _load_sample()
        d["layers"]["L5_semantic_entities"][0]["bbox_size_xyz_m"] = [1.0, 0.0, 1.0]
        d["layers"]["L6_episodic_kb"]["dynamic_obstacle_hz"] = 250.0
        res = vsm.validate_semantic_map(d)
        codes = {e.code for e in res.errors}
        self.assertIn("INVALID_ENTITY_SIZE", codes)
        self.assertIn("INVALID_L6_HZ", codes)

    def test_15_rejects_bad_fleet_sync_sha256_and_revision(self) -> None:
        d = _load_sample()
        d["fleet_sync"]["revision"] = 0
        d["fleet_sync"]["sha256_manifest"] = "not-a-valid-sha256"
        res = vsm.validate_semantic_map(d)
        codes = {e.code for e in res.errors}
        self.assertIn("INVALID_FLEET_REVISION", codes)
        self.assertIn("INVALID_SHA256_MANIFEST", codes)

    def test_16_strict_json_rejects_duplicate_keys_nan_and_deep_nesting(self) -> None:
        for bad in (
            '{"a": 1, "a": 2}',
            '{"x": NaN}',
            '{"x": Infinity}',
            ("[" * 80) + ("]" * 80),
        ):
            with self.assertRaises(vsm.StrictJSONError):
                vsm.strict_json_loads(bad)

    def test_17_cli_validates_and_exports_standalone_html_with_xss_escaping(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            html_out = Path(tmp) / "map.html"
            buf = io.StringIO()
            with redirect_stdout(buf):
                rc = vsm.main([str(SAMPLE_MAP), "--export-html", str(html_out)])
            self.assertEqual(rc, 0)
            payload = json.loads(buf.getvalue())
            self.assertTrue(payload["passed"])
            rendered = html_out.read_text(encoding="utf-8")
            self.assertIn("<!DOCTYPE html>", rendered)
            self.assertIn("2.5D Isometric", rendered)
            self.assertIn("shanghai-robotics-showroom-f1", rendered)
            self.assertNotIn("http://", rendered)
            self.assertNotIn("https://cdn", rendered)

            # Verify script-breakout escaping in render_semantic_map_html
            d = _load_sample()
            d["layers"]["L5_semantic_entities"][0]["label"] = "</script><img src=x onerror=alert(1)>"
            s = vsm.validate_semantic_map(d)
            esc_html = vsm.render_semantic_map_html(d, s)
            self.assertNotIn("</script><img", esc_html)

    def test_18_cli_returns_exit_1_on_invalid_map_and_exit_2_on_malformed_json(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            bad_map = Path(tmp) / "bad_map.json"
            d = _load_sample()
            d["layers"]["L4_named_anchors"][0]["pose_xy_yaw"] = [13.0, 11.0, 0.0]
            bad_map.write_text(json.dumps(d), encoding="utf-8")
            buf1 = io.StringIO()
            with redirect_stdout(buf1):
                rc1 = vsm.main([str(bad_map)])
            self.assertEqual(rc1, 1)

            broken = Path(tmp) / "broken.json"
            broken.write_text('{"map_id": "a", "map_id": "b"}', encoding="utf-8")
            buf2 = io.StringIO()
            with redirect_stdout(buf2):
                rc2 = vsm.main([str(broken)])
            self.assertEqual(rc2, 2)


if __name__ == "__main__":
    unittest.main()
