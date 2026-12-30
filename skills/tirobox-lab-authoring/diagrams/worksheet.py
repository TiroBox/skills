"""Compact figures for the TiroBox lesson panel. All layouts use a 400-unit viewBox."""

import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.sax.saxutils import escape

import kit

PAPER = "#ffffff"
INK = "#1b2233"
TEXT = "#2b3748"
BLUE = "#2f5a94"
EDGE = "#657286"
FIELD = "#e3ebf7"
TEAL = "#1b6a6a"
BOARD = "#e1f0ef"
CHROME = "#f5f7fa"
MONO = "Geist Mono, JetBrains Mono, monospace"
SANS = "Geist, Inter, sans-serif"


class Figure:
    def __init__(self, title, height):
        if len(title) > 34:
            raise ValueError("Use a shorter title")
        if kit.LOGO and len(title) > 22:
            raise ValueError("Use a shorter title to leave room for the logo")
        self.height = height + 8
        self.parts = [
            f'<rect width="400" height="{self.height}" fill="{BOARD}"/>',
            f'<pattern id="dots" width="16" height="16" patternUnits="userSpaceOnUse"><circle cx="8" cy="8" r="0.85" fill="{TEAL}" opacity=".14"/></pattern>',
            f'<rect width="400" height="{self.height}" fill="url(#dots)"/>',
            f'<rect width="400" height="42" fill="{TEAL}"/>',
        ]
        self.line(
            "M24 11h8v6h-8Z M18 25h8v6h-8Z M30 25h8v6h-8Z M28 17v4 M22 25v-4h12v4",
            PAPER,
            1.6,
        )
        self.text(50, 27, title, PAPER, 18, bold=True)
        if kit.LOGO:
            self.parts.append(
                f'<image href="{kit.LOGO}" x="302" y="8" width="78" height="26" preserveAspectRatio="xMaxYMid meet"/>'
            )
        self.parts.append('<g transform="translate(0 8)">')

    def text(
        self, x, y, value, color=INK, size=16, mono=False, bold=False, anchor="start"
    ):
        font = MONO if mono else SANS
        weight = 600 if bold else 400
        self.parts.append(
            f'<text text-anchor="{anchor}" x="{x}" y="{y}" xml:space="preserve" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>'
        )

    def line(self, path, color=EDGE, width=1.5, fill="none"):
        self.parts.append(
            f'<path d="{path}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round" fill="{fill}"/>'
        )

    def save(self, path):
        path = Path(path)
        if path.suffix != ".png":
            raise ValueError("Choose a .png output file")
        path.parent.mkdir(parents=True, exist_ok=True)
        svg = (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="400" height="{self.height}" viewBox="0 0 400 {self.height}">'
            + "".join(self.parts)
            + "</g></svg>"
        )
        with TemporaryDirectory(dir=path.parent) as folder:
            source = Path(folder) / "figure.svg"
            source.write_text(svg, encoding="utf-8")
            subprocess.run(
                ["sh", Path(__file__).with_name("render.sh"), source],
                check=True,
                stdout=subprocess.DEVNULL,
            )
            source.with_suffix(".png").replace(path)


def window(fig, y, kind, name, lines, focus=None):
    """Draw a file, terminal or browser. Return the bottom edge for a connector."""
    if not 1 <= len(lines) <= 5 or any(len(line) > 34 for line in lines):
        raise ValueError("Use 1 to 5 lines of at most 34 characters")
    if focus is not None and not 0 <= focus < len(lines):
        raise ValueError("Focus must select a visible line")
    if len(name) > 29:
        raise ValueError("Shorten the window label")
    bottom = y + 51 + 28 * len(lines)
    if kind == "file":
        fig.line(f"M20 {y}H354l26 26V{bottom}H20Z M354 {y}v26h26", fill=PAPER)
        fig.text(36, y + 25, name, mono=True, bold=True)
    elif kind in ("terminal", "browser"):
        fig.line(f"M20 {y + 36}v-30q0 -6 6 -6H374q6 0 6 6v30", fill=CHROME)
        fig.line(f"M20 {y + 36}V{bottom - 6}q0 6 6 6H374q6 0 6 -6V{y + 36}", fill=PAPER)
        if kind == "terminal":
            fig.line(f"M34 {y + 12}l6 6 -6 6 m10 0h8", INK, 2)
        else:
            fig.line(f"M35 {y + 18}h17m-11 -6l-6 6 6 6", INK, 2)
        fig.text(64, y + 24, name, bold=True)
    else:
        raise ValueError(f"Unknown window type {kind}")
    fig.line(f"M20 {y + 36}H380", EDGE, 1)
    for i, line in enumerate(lines):
        top = y + 44 + 28 * i
        if i == focus:
            fig.line(f"M21 {top}h358v28H21Z", FIELD, 0, FIELD)
            fig.line(f"M22 {top + 1}v26", BLUE, 3)
        fig.text(36, top + 20, line, BLUE if i == focus else INK, mono=True)
    return bottom


def wireframe(path, title, first, *, link=None, second=None):
    """A window is (kind, name, lines, optional highlighted line index)."""
    if bool(second) != bool(link):
        raise ValueError("Connect the two windows with a label")
    if link and len(link) > 38:
        raise ValueError("Shorten the connection label")
    if second and len(first) == len(second) == 4:
        raise ValueError("Highlight only one line per figure")
    height = 121 + 28 * len(first[2])
    if second:
        height += 109 + 28 * len(second[2])
    fig = Figure(title, height)
    y = window(fig, 52, *first)
    if second:
        fig.line(f"M54 {y}v50m-6 -6l6 6 6 -6", INK, 1.7)
        fig.text(70, y + 34, link, TEXT)
        window(fig, y + 58, *second)
    fig.save(path)


def command(path, title, host, parts, *, focus):
    """Trace the words of a command to their meanings, right to left."""
    if not 2 <= len(parts) <= 4 or not 0 <= focus < len(parts):
        raise ValueError("Choose 2 to 4 parts and highlight one")
    fig = Figure(title, 144 + 34 * len(parts))
    line = "$ " + " ".join(word for word, _ in parts)
    window(fig, 52, "terminal", host, [line])
    start = 2
    for i, (word, meaning) in enumerate(parts):
        x = 36 + 9.6 * (start + len(word) / 2)
        y = 151 + 34 * (len(parts) - 1 - i)
        color = BLUE if i == focus else EDGE
        span = len(word) * 4.8 - 1
        fig.line(
            f"M{x - span} 121h{2 * span} M{x} 121V{y}h12",
            color,
            2 if i == focus else 1.3,
        )
        if x + 19 + len(meaning) * 8 > 390:
            raise ValueError(f"Shorten the label for {word}")
        fig.text(x + 19, y + 5, meaning, BLUE if i == focus else TEXT, bold=i == focus)
        start += len(word) + 1
    fig.save(path)


def route(path, title, source, destination, device, *, links, ports, browser=False):
    """Show one packet crossing a device between two endpoints."""
    if any(len(port) > 11 for port in ports) or any(len(label) > 10 for label in links):
        raise ValueError("Shorten the network labels")
    fig = Figure(title, 326)
    if browser:
        fig.line(
            "M44 58H124V108H44Z M44 72H124 M51 65h2m5 0h2m5 0h2 M56 83H112 M56 91H91 M56 99H102",
            INK,
            1.8,
            PAPER,
        )
    else:
        fig.line(
            "M49 103V59H119V103Z M40 103H128L121 109H47Z M61 72l6 6 -6 6m11 0h10",
            INK,
            1.8,
            PAPER,
        )
    for y in (59, 86):
        fig.line(
            f"M280 {y}h72v22h-72Z m9 11h3m6 0h3m27 -4v8m6 -8v8m6 -8v8", INK, 1.8, PAPER
        )
    for x, (name, address) in [(84, source), (316, destination)]:
        fig.text(x, 134, name, bold=True, anchor="middle")
        fig.text(x, 156, address, TEXT, mono=True, anchor="middle")
    fig.line("M84 167V218m-6 -6l6 6 6 -6 M316 222V171m-6 6l6 -6 6 6", INK, 1.8)
    fig.text(96, 197, links[0])
    fig.text(304, 197, links[1], anchor="end")
    fig.line("M20 223H380V306H20Z", EDGE, 1.5, CHROME)
    fig.line("M29 233H139V263H29Z M261 233H371V263H261Z", EDGE, 1.4, PAPER)
    fig.line("M139 248H261 M253 241l8 7 -8 7", BLUE, 2.5)
    fig.text(84, 254, ports[0], mono=True, anchor="middle")
    fig.text(316, 254, ports[1], mono=True, anchor="middle")
    fig.text(200, 291, device, bold=True, anchor="middle")
    fig.save(path)
