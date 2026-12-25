import json
import tempfile
import unittest
from pathlib import Path
from argparse import Namespace

from devpilot.cli import format_json, validate_json, organize_files


class DevPilotTests(unittest.TestCase):

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.folder = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def test_valid_json(self):
        file = self.folder / "valid.json"
        file.write_text('{"name":"DevPilot"}', encoding="utf-8")

        self.assertEqual(
            validate_json(Namespace(file=str(file))), 0
        )

    def test_invalid_json(self):
        file = self.folder / "invalid.json"
        file.write_text('{"name":}', encoding="utf-8")

        self.assertEqual(
            validate_json(Namespace(file=str(file))), 1
        )

    def test_format_json_in_place(self):
        file = self.folder / "data.json"
        file.write_text('{"name":"DevPilot","version":"0.1"}', encoding="utf-8")

        result = format_json(
            Namespace(file=str(file), in_place=True)
        )

        self.assertEqual(result, 0)
        self.assertEqual(json.loads(file.read_text()), {
            "name": "DevPilot",
            "version": "0.1"
        })
        self.assertIn("\n", file.read_text())

    def test_organize_preview_does_not_move(self):
        file = self.folder / "photo.png"
        file.write_text("test", encoding="utf-8")

        result = organize_files(
            Namespace(directory=str(self.folder), apply=False)
        )

        self.assertEqual(result, 0)
        self.assertTrue(file.exists())

    def test_organize_moves_files(self):
        file = self.folder / "photo.png"
        file.write_text("test", encoding="utf-8")

        result = organize_files(
            Namespace(directory=str(self.folder), apply=True)
        )

        self.assertEqual(result, 0)
        self.assertTrue((self.folder / "png" / "photo.png").exists())
        self.assertFalse(file.exists())


if __name__ == "__main__":
    unittest.main()
