"""Electrical Rotary loads R5 (13.11.2026), not the 09.12.2025 datasheet.

R5 keeps the same 24-column Electrical Actuator sheet but adds enclosure
variants (GP IP 56 vs Weatherproof), so Model+Voltage is no longer unique.
Cascade is Model / Voltage / Enclosure. Old E021GN01 / E021GJ01 collisions
are recoded; six H-series codes are reused across different models.
"""
import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "app"))
from catalog import find_catalog_file, Catalog, ELECTRICAL_ROTARY  # noqa: E402

DATA = Path(__file__).resolve().parent.parent / "data"


class TestElectricalRotaryR5(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        path = find_catalog_file(
            DATA, ELECTRICAL_ROTARY.file_substring, ELECTRICAL_ROTARY.path_contains
        )
        cls.src = path
        cls.cat = Catalog(ELECTRICAL_ROTARY, path, DATA)
        cls.codes = [str(r.get("c1")) for r in cls.cat.rows]
        cls.by_code_rows = {}
        for r in cls.cat.rows:
            cls.by_code_rows.setdefault(str(r.get("c1")), []).append(r)

    def test_loads_the_r5_file(self):
        self.assertIn("R5 13.11.2026", self.src.name)

    def test_row_count(self):
        self.assertEqual(len(self.cat.rows), 175)

    def test_cascade_includes_enclosure(self):
        keys = [k for k, _col, _lab in ELECTRICAL_ROTARY.cascade]
        self.assertEqual(keys, ["model", "voltage", "enclosure"])

    def test_old_gn01_collision_is_recoded(self):
        rows = self.by_code_rows["E021GN01"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(str(rows[0].get("c5")), "EA-21/D")
        self.assertIn("E021GN02", self.by_code_rows)
        self.assertEqual(str(self.by_code_rows["E021GN02"][0].get("c5")), "EA-21/E")

    def test_missing_gx02_variant_is_present(self):
        rows = self.by_code_rows["E021GX02"]
        self.assertEqual(len(rows), 1)
        self.assertEqual(str(rows[0].get("c5")), "EA-21/E")
        self.assertEqual(str(rows[0].get("c6")), "110 VAC 60 Hz")

    def test_new_l2_and_h_series_models_present(self):
        models = {str(r.get("c5")) for r in self.cat.rows}
        for m in ("EA-21/D/L2", "QM-200H/D", "QM-2000H/D", "SD-1001-10-ECO-S-0.5"):
            self.assertIn(m, models)

    def test_ea21d_24vdc_splits_on_enclosure(self):
        wp = self.cat.resolve({
            "model": "EA-21/D",
            "voltage": "24 VDC",
            "enclosure": "Weatherproof IP 67",
        })
        gp = self.cat.resolve({
            "model": "EA-21/D",
            "voltage": "24 VDC",
            "enclosure": "General Purpose IP 56",
        })
        self.assertIsNotNone(wp)
        self.assertIsNotNone(gp)
        self.assertEqual(wp["match_count"], 1)
        self.assertEqual(gp["match_count"], 1)
        self.assertEqual(wp["primary"], "E021WK01")
        self.assertEqual(gp["primary"], "E021GK01")

    def test_model_voltage_alone_is_not_unique_for_ea21d(self):
        partial = self.cat.resolve({"model": "EA-21/D", "voltage": "24 VDC"})
        self.assertIsNotNone(partial)
        self.assertGreater(partial["match_count"], 1)


if __name__ == "__main__":
    unittest.main()
