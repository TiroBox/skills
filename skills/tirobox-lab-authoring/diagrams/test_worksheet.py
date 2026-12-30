"""Run with python3 -B diagrams/test_worksheet.py from the skill directory."""

import os
import struct
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from worksheet import command, wireframe

HERE = Path(__file__).resolve().parent


class WorksheetTest(unittest.TestCase):
    def test_render_twice(self):
        with tempfile.TemporaryDirectory() as work:
            recipe = Path(work) / "draw.py"
            recipe.write_bytes((HERE / "example.py").read_bytes())
            output = Path(work) / "static"
            output.mkdir()
            original = output / "other.svg"
            original.write_text("<svg/>")
            for _ in range(2):
                subprocess.run(
                    [sys.executable, "-B", recipe],
                    env={**os.environ, "TIRO_DIAGRAMS": str(HERE)},
                    check=True,
                )
            self.assertEqual(original.read_text(), "<svg/>")
            for stem in ("copy", "backup", "route"):
                data = (output / f"{stem}.png").read_bytes()
                self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
                self.assertEqual(struct.unpack_from(">I", data, 16)[0], 800)

    def test_pair_needs_a_label_and_one_focus(self):
        sample = ("file", "note.txt", ["Meet at noon"], 0)
        with self.assertRaises(ValueError):
            wireframe("unused.png", "Notes", sample, second=sample[:3])
        with self.assertRaises(ValueError):
            wireframe("unused.png", "Notes", sample, link="Copy", second=sample)

    def test_refuse_crowded_layout(self):
        with self.assertRaises(ValueError):
            wireframe("unused.png", "Syntax", ("terminal", "box", ["a" * 35]))
        with self.assertRaises(ValueError):
            command("unused.png", "Syntax", "box", [("a", "x")] * 5, focus=0)


if __name__ == "__main__":
    unittest.main()
