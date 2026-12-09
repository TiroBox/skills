"""Lesson diagram kit: the console look, Inter for words, JetBrains Mono for code.

Import it from a lesson's own draw script, build SVGs, then render them with
render.sh. Every diagram is 880 wide; the lesson panel scales it down.

    import sys; sys.path.insert(0, "<skill>/diagrams")
    from kit import *
    use_logo("logo.png")   # only if the author wants their logo
    command_parts("cmd-ls.svg", "Reading a command",
                  [("ls", "cmd", "lists a folder"), ("-l", "opt", "shows details"), ("/var/log", "arg", "the folder to list")])
"""

SANS, MONO = "Inter", "'JetBrains Mono', monospace"
BG, BORDER, CARD, INK, MUTED, LINE = "#1f2226", "#414449", "#272a2f", "#eff1f5", "#a1a3a7", "#6d7075"
GREEN, BLUE, RED = "#82e778", "#7b9dc9", "#ff6b6b"   # green: you, here, the thing to notice; blue: the other thing; red: wrong
W = 880
CW = 0.6  # JetBrains Mono advance per em


LOGO, LOGO_W = "", 140


def use_logo(path):
    """Put the organisation's logo (PNG or SVG) top right of every diagram drawn after this call."""
    global LOGO
    import base64
    kind = "image/svg+xml" if path.lower().endswith(".svg") else "image/png"
    with open(path, "rb") as f:
        LOGO = f"data:{kind};base64," + base64.b64encode(f.read()).decode()


def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class Diagram:
    """One framed diagram: dark card, a short upper-case mono title top left."""

    def __init__(self, h, title, w=W):
        self.w, self.h = w, h
        self.o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img">',
                  '<defs>' + "".join(
                      f'<marker id="ar-{n}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto">'
                      f'<path d="M0 0 L10 5 L0 10 z" fill="{c}"/></marker>'
                      for n, c in (("muted", MUTED), ("green", GREEN), ("blue", BLUE), ("red", RED))) + '</defs>',
                  f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="10" fill="{BG}" stroke="{BORDER}"/>',
                  f'<text x="28" y="36" font-family="{MONO}" font-size="14" letter-spacing="1.2" fill="{MUTED}">{esc(title.upper())}</text>']

    def add(self, s):
        self.o.append(s)

    def text(self, x, y, t, size=17, color=INK, mono=False, weight=400, anchor="start"):
        ff = MONO if mono else SANS
        self.add(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{ff}" font-size="{size}" '
                 f'font-weight="{weight}" fill="{color}" xml:space="preserve">{esc(t)}</text>')

    def spans(self, x, y, parts, size=17, mono=True):
        """One line in several colours: parts = [(text, colour), ...]."""
        ff = MONO if mono else SANS
        self.add(f'<text x="{x}" y="{y}" font-family="{ff}" font-size="{size}" xml:space="preserve">' +
                 "".join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in parts) + '</text>')

    def box(self, x, y, w, h, title=None, sub=None, stroke=BORDER, fill=CARD, outline=False, mono=False):
        f = "none" if outline else fill
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{f}" stroke="{stroke}" stroke-width="1.5"/>')
        if title:
            ty = y + h / 2 + (6 if not sub else -4)
            self.text(x + w / 2, ty, title, 17, INK, mono=mono, weight=400 if mono else 600, anchor="middle")
        if sub:
            self.text(x + w / 2, y + h / 2 + 20, sub, 14, MUTED, anchor="middle")

    def arrow(self, x1, y1, x2, y2, color="muted", dashed=False):
        """Straight arrow; keep it horizontal or vertical. color: muted, green, blue, red."""
        c = {"muted": MUTED, "green": GREEN, "blue": BLUE, "red": RED}[color]
        d = ' stroke-dasharray="5 4"' if dashed else ""
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="2"{d} marker-end="url(#ar-{color})"/>')

    def elbow(self, points, color="muted"):
        """Orthogonal path through points [(x, y), ...], arrow at the end."""
        c = {"muted": MUTED, "green": GREEN, "blue": BLUE, "red": RED}[color]
        d = "M" + " L".join(f"{x} {y}" for x, y in points)
        self.add(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="2" stroke-linejoin="round" marker-end="url(#ar-{color})"/>')

    def bracket(self, x, y, w, color):
        self.add(f'<path d="M{x+2} {y} V{y+8} H{x+w-2} V{y}" fill="none" stroke="{color}" stroke-width="2"/>')

    def rule(self, y):
        self.add(f'<line x1="28" y1="{y}" x2="{self.w-28}" y2="{y}" stroke="{BORDER}"/>')

    def save(self, name):
        if LOGO:
            self.add(f'<image x="{self.w-28-LOGO_W}" y="14" width="{LOGO_W}" height="28" '
                     f'preserveAspectRatio="xMaxYMid meet" href="{LOGO}"/>')
        self.add("</svg>")
        with open(name, "w") as f:
            f.write("\n".join(self.o))


def command_parts(name, title, segs, size=26):
    """Reading a command: the command line big, brackets with command/option/argument
    under each part, then one row per part with what it means.
    segs = [(text, kind, meaning), ...], kind one of:
      "sudo" (runs the rest as the admin), "cmd" (the program), "sub" (a subcommand like
      install or status), "opt" (an option, starts with -), "arg" (what it works on).
    size: the command line's font size; lower it (20, 22) when a long line passes the 880 width."""
    fs = size
    cw = fs * CW
    d = Diagram(196 + 34 * len(segs), title)
    x, yb = 56, 100
    rows = []
    for text, kind, meaning in segs:
        col = {"sudo": MUTED, "cmd": INK, "sub": INK, "opt": BLUE, "arg": GREEN}[kind]
        word = {"sudo": "as admin", "cmd": "command", "sub": "subcommand", "opt": "option", "arg": "argument"}[kind]
        tw = len(text) * cw
        d.text(x, yb, text, fs, col, mono=True, weight=600 if kind in ("cmd", "sudo") else 400)
        d.bracket(x, yb + 14, tw, col)
        d.text(x + tw / 2, yb + 46, word, 15, col, weight=600, anchor="middle")
        rows.append((text, col, meaning))
        x += max(tw, len(word) * 8.6 + 14) + cw   # a short part gets room for its label
    d.rule(yb + 72)
    key_w = max(len(t) for t, _, _ in rows) * 17 * CW + 24
    ry = yb + 108
    for text, col, meaning in rows:
        d.text(56, ry, text, 17, col, mono=True)
        d.text(56 + key_w, ry, meaning, 17)
        ry += 34
    d.save(name)


def token_parts(name, title, parts):
    """Read a line that is one word, like a prompt or a path: drawn contiguous,
    brackets under the parts that mean something, then one row each.
    parts = [(text, colour, meaning or None), ...]; None draws the text unbracketed."""
    fs = 34
    cw = fs * CW
    rows = [p for p in parts if p[2]]
    d = Diagram(196 + 32 * len(rows), title)
    x, yb = 56, 108
    for text, col, meaning in parts:
        tw = len(text) * cw
        d.text(x, yb, text, fs, col, mono=True, weight=600)
        if meaning:
            d.bracket(x, yb + 14, tw, col)
        x += tw
    d.rule(yb + 50)
    key_w = max(len(t) for t, _, _ in rows) * 18 * CW + 32
    ry = yb + 88
    for text, col, meaning in rows:
        d.text(56, ry, text, 18, col, mono=True)
        d.text(56 + key_w, ry, meaning, 17)
        ry += 32
    d.save(name)


def terminal(d, x, y, w, h, lines):
    """A terminal window as a wireframe: outline, title bar with three dots, lines of
    coloured spans. lines = [[(text, colour), ...], ...]. Use PROMPT for the prompt."""
    d.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    d.add(f'<line x1="{x}" y1="{y+26}" x2="{x+w}" y2="{y+26}" stroke="{LINE}" stroke-width="1.5"/>')
    for i in range(3):
        d.add(f'<circle cx="{x+16+i*14}" cy="{y+13}" r="4" fill="none" stroke="{LINE}" stroke-width="1.5"/>')
    ly = y + 52
    for parts in lines:
        d.spans(x + 14, ly, parts, 13.5)
        ly += 24


PROMPT = [("student@box ", GREEN), ("~ ", BLUE), ("❯ ", GREEN)]


def step(d, x, y, n, text):
    """A numbered caption: green ring with the number, then the text."""
    d.add(f'<circle cx="{x+11}" cy="{y-5}" r="11" fill="none" stroke="{GREEN}" stroke-width="1.5"/>')
    d.text(x + 11, y, str(n), 13, GREEN, weight=600, anchor="middle")
    d.text(x + 30, y, text, 16)


def tree(d, rows, parent, top, here=None, highlight=None):
    """A folder tree. rows = [(label, depth), ...]; parent = {child_index: parent_index};
    here = row index boxed in green with "you are here"; highlight = {(p, c): colour}."""
    x = lambda dep: 56 + 40 * dep
    y = lambda i: top + 34 * i
    highlight = highlight or {}
    for i, (label, dep) in enumerate(rows):
        if i in parent:
            p = parent[i]
            px = x(rows[p][1]) + 6
            col, sw = (highlight[(p, i)], 3) if (p, i) in highlight else (LINE, 1.5)
            d.add(f'<path d="M{px} {y(p)+8} V{y(i)-9} q0 4 4 4 H{x(dep)-6}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round"/>')
    for i, (label, dep) in enumerate(rows):
        if i == here:
            d.add(f'<rect x="{x(dep)-8}" y="{y(i)-19}" width="{len(label)*18*CW+20}" height="28" rx="6" fill="#23262b" stroke="{GREEN}" stroke-width="1.5"/>')
            d.text(x(dep) + len(label) * 18 * CW + 26, y(i) - 1, "you are here", 16, GREEN, weight=600)
        d.text(x(dep), y(i), label, 18, INK, mono=True)


def mapping(name, title, rows):
    """What you typed and what it really means. rows = [(typed, means, note, ok), ...];
    ok True draws green "exists", False red "doesn't exist", None no verdict."""
    d = Diagram(60 + 96 * len(rows), title)
    y = 92
    for typed, means, note, ok in rows:
        col = GREEN if ok else (RED if ok is False else INK)
        d.text(56, y, typed, 19, INK, mono=True)
        d.arrow(262, y - 6, 318, y - 6)
        d.text(332, y, means, 19, col, mono=True)
        d.text(56, y + 28, note, 15, MUTED)
        if ok is not None:
            d.text(852, y, ("✓ " if ok else "✗ ") + ("exists" if ok else "doesn't exist"), 17, col, weight=600, anchor="end")
        y += 96
    d.save(name)
