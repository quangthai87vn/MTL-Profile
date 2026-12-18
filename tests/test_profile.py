"""Run with python -m unittest discover -s tests from the repository root."""

import json
from pathlib import Path
from shutil import copytree
from tempfile import TemporaryDirectory
import unittest

from scripts import build


class MTLProfileTest(unittest.TestCase):
    def setUp(self):
        self.data = build.read_json(build.ROOT / "data/mtl.json")

    def test_repository_matches_exports(self):
        self.assertEqual(build.build(), self.data)

    def test_production_gate(self):
        self.data["status"] = "draft"
        with self.assertRaisesRegex(ValueError, "Bản nháp"):
            build.validate(self.data, production=True)
        self.data["status"] = "approved"
        build.validate(self.data, production=True)

    def test_invalid_profile_fields(self):
        cases = [
            (("retail", "contacts", "sales", "phone"), "000"),
            (("retail", "channels", "map"), "javascript:void(0)"),
            (("retail", "checkedAt"), "2026-02-30"),
            (("retail", "offerings", 0, "contact"), "unknown"),
            (("brands", "mtl-technology", "logo", "path"), "../logo.png"),
            (("brands", "my-tho-laptop", "logo", "sha256"), "0" * 64),
            (("brands", "mtl-technology", "logo", "width"), 1),
            (("theme", "colors", "primary"), "#FFA"),
            (("theme", "colors", "money"), "#FFFFFF"),
            (("theme", "font"), "Arial; color: red"),
            (("theme", "spacingPx"), [8, 4, 12, 16, 24, 32]),
            (("schemaVersion",), 99),
            (("privateNotes",), "test")
        ]
        for path, bad in cases:
            with self.subTest(field=path):
                data = json.loads(json.dumps(self.data))
                node = data
                for part in path[:-1]:
                    node = node[part]
                node[path[-1]] = bad
                with self.assertRaises(ValueError):
                    build.validate(data)

    def test_duplicate_offering_and_key(self):
        services = self.data["retail"]["offerings"]
        services.append(services[0])
        with self.assertRaisesRegex(ValueError, "Trùng mã"):
            build.validate(self.data)
        with self.assertRaisesRegex(ValueError, "Trùng khóa"):
            build.unique_keys([("name", "a"), ("name", "b")])

    def test_stale_exports_and_rebuild(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            for folder in ("assets", "data", "schema"):
                copytree(build.ROOT / folder, root / folder)
            build.build(root, write=True)
            css = root / "dist/mtl.css"
            css.write_text("stale", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "chưa đồng bộ"):
                build.build(root)
            build.build(root, write=True)
            self.assertEqual(build.build(root), self.data)


if __name__ == "__main__":
    unittest.main()
