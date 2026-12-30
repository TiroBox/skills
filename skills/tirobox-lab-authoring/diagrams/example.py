"""Copy beside lab.md, then run python3 draw.py. Only these PNGs are replaced."""

import os
import sys
from pathlib import Path

default = Path.home() / ".agents/skills/tirobox-lab-authoring/diagrams"
sys.path.insert(0, os.getenv("TIRO_DIAGRAMS", str(default)))
from worksheet import command, route, wireframe  # noqa: E402

out = Path(__file__).resolve().parent / "static"
command(
    out / "copy.png",
    "Copy a note",
    "station",
    [("cp", "Copy a file"), ("note.txt", "Read this file"), ("note.bak", "Write here")],
    focus=2,
)
wireframe(
    out / "backup.png",
    "After the meeting moves",
    ("file", "note.bak", ["Meet at noon"]),
    link="Read both files after editing note.txt",
    second=(
        "terminal",
        "station",
        ["$ cat note.txt", "Meet at two", "$ cat note.bak", "Meet at noon"],
        3,
    ),
)
route(
    out / "route.png",
    "A ping across two networks",
    ("laptop", "10.0.1.20"),
    ("server", "10.0.2.20"),
    "router",
    links=("Left LAN", "Right LAN"),
    ports=("10.0.1.10", "10.0.2.10"),
)
