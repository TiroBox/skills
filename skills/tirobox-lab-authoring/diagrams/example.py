"""An example lesson draw.py (permissions): copy it beside a lab.md, point SKILL at this folder, run python3 draw.py."""
import glob, os, subprocess, sys

SKILL = os.environ.get("TIRO_DIAGRAMS", os.path.expanduser("~/.agents/skills/tirobox-lab-authoring/diagrams"))
sys.path.insert(0, SKILL)
from kit import *  # noqa: E402,F403

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "static"))

token_parts("perms.svg", "Reading permissions", [
    ("-", INK, "a file (d is a folder)"),
    ("rwx", GREEN, "the owner"),
    ("r-x", BLUE, "the group"),
    ("---", INK, "everyone else"),
])

# who can do what with -rwxr-x---
d = Diagram(300, "Who can do what")
cols = [("r", "read"), ("w", "change"), ("x", "run")]
cx = [420, 580, 740]
for (letter, word), x in zip(cols, cx):
    d.text(x - 40, 96, letter, 17, GREEN, mono=True, weight=600)
    d.text(x - 18, 96, word, 17)
d.rule(118)
rows = [("owner", "rwx", GREEN), ("group", "r-x", BLUE), ("others", "---", INK)]
for i, (who, set3, col) in enumerate(rows):
    y = 166 + 48 * i
    d.text(56, y, who, 17, INK, weight=600)
    d.text(180, y, set3, 18, col, mono=True)
    for ch, x in zip(set3, cx):
        if ch == "-":
            d.text(x, y, "no", 16, INK, anchor="middle")
        else:
            d.text(x, y, "✓", 20, GREEN, weight=600, anchor="middle")
d.save("who-can.svg")

command_parts("cmd-chmod.svg", "Reading chmod u+x hello.sh", [
    ("chmod", "cmd", "changes permissions"),
    ("u+x", "arg", "the owner may run it"),
    ("hello.sh", "arg", "the file to change"),
])

# the three parts of a change like u+x or go-r
d = Diagram(330, "Building a change")
heads = [(56, "who"), (330, "give or take"), (604, "which")]
groups = [
    [("u", "the owner"), ("g", "the group"), ("o", "others")],
    [("+", "gives"), ("-", "takes away")],
    [("r", "read"), ("w", "change"), ("x", "run")],
]
for (x, head), items in zip(heads, groups):
    d.text(x, 88, head, 16, INK, weight=600)
    for j, (k, meaning) in enumerate(items):
        y = 126 + 34 * j
        d.text(x, y, k, 18, GREEN, mono=True, weight=600)
        d.text(x + 30, y, meaning, 17)
d.rule(236)
for y, k, meaning in ((276, "u+x", "the owner may run it"), (308, "go-r", "the group and others can't read it")):
    d.text(56, y, k, 18, GREEN, mono=True, weight=600)
    d.text(130, y, meaning, 17)
d.save("mode.svg")

# the same command as student and through sudo as root
d = Diagram(220, "What sudo changes")
for i, (cmd, who, result, col) in enumerate([
        ("cat /srv/shared/report.txt", "as student", "Permission denied", RED),
        ("sudo cat /srv/shared/report.txt", "as root", "prints the report", GREEN)]):
    y = 104 + 72 * i
    if cmd.startswith("sudo"):
        d.spans(56, y, [("sudo ", GREEN), (cmd[5:], INK)], 17)
    else:
        d.text(56, y, cmd, 17, INK, mono=True)
    d.arrow(392, y - 6, 432, y - 6)
    d.text(446, y, who, 17, BLUE if i == 0 else GREEN, weight=600)
    d.arrow(560, y - 6, 600, y - 6)
    d.text(614, y, result, 17, col, weight=600)
d.save("sudo.svg")

svgs = sorted(glob.glob("*.svg"))
subprocess.run(["sh", os.path.join(SKILL, "render.sh"), *svgs], check=True)
for s in svgs:
    os.remove(s)
