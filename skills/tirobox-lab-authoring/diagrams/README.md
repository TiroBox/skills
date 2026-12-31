# Lesson diagrams

Start with the part of the lesson a learner needs to see. Trace one request, read one line, or compare two outcomes. Keep the commands and expected output in the lesson text so it also works without the picture.

## Draw a figure

Use Python 3 and `rsvg-convert` from librsvg. From a lesson folder, copy the [template](example.py) into a new `draw.py`, keep the layout you need and change its data. Set `TIRO_DIAGRAMS` to the skill's `diagrams` directory if you installed it elsewhere.

```sh
# Start a new recipe without replacing an existing one
cp -n ~/.agents/skills/tirobox-lab-authoring/diagrams/example.py draw.py
# Render just the named PNGs in static/
python3 draw.py
```

Keep the recipe with the lesson source. The renderer builds SVGs in a temporary folder and replaces only the named PNGs after a successful render. Keep only images you reference. To add a requested logo, call `kit.use_logo("logo.png")` after importing `kit` and before drawing. Use a short title.

## Choose a wireframe

### Read a command

Use `command(path, title, host, parts, focus=...)` for two to four pairs of words and meanings. Use the exact command in the lesson. Keep the last label short because it starts near the right edge. Count from zero when choosing the part to highlight.

![The cp command reads note.txt and writes the copy to note.bak.](static/copy.png)

### Follow a change

Use `wireframe(path, title, first, link=..., second=...)` to connect two views. Name the action on the arrow. For a single view, leave out both `link` and `second`.

Each view takes a kind (`file`, `table`, `terminal` or `browser`), a name and one to five lines of up to 34 characters. Add a zero-based line number to the view that deserves attention. Keep the file name, prompt, spelling and case consistent with the lesson. Trim unrelated lines. For two states of one machine, name the views `box / Before` and `box / After`: the state is drawn at the right. A table takes its header row as the name.

![After the original changes to two, reading the backup still gives noon.](static/backup.png)

### Trace a request

Use `route(path, title, source, destination, device, links=..., ports=...)` to follow one direction through a machine with two interfaces. Each endpoint pairs a name with its address. Label the connections with the network names or service ports and give the two interface addresses in travel order. Set `browser=True` for a request from Preview.

![The laptop sends the ping to 10.0.1.10 and the router forwards it through 10.0.2.10 to the server.](static/route.png)

## Name the parts

| Part | Rule | Example |
|---|---|---|
| Title | A short phrase for what the picture shows, never an instruction | The path of a ping |
| View | The machine, file or address as the lesson writes it | `box`, `before.txt` |
| State | Before or After, at the right of the view | `box / After` |
| Arrow | What happens between the two views | systemd starts a new process |
| Command part | A few plain words for what it is | the log reader |

## Visual rules

| Element | Rule |
|---|---|
| Canvas | Use the plain slab `#d9e0ec`, 400 units across with 20 units of inset. Export at 2×. |
| Type | Use Geist Semibold 16 for titles, Geist 16 for labels and Geist Mono 16 for commands and output. |
| Heading | Start each figure with its title in ink on the slab. The slab separates the illustration from the lesson and its command blocks. Add no band, symbol or pattern. |
| Objects | Keep the objects white. Give terminals a prompt, files a folded corner and network devices a recognizable outline. Use ink `#1b2233`, edges `#7f8ba3` and pale headers `#f6f8fc`. |
| Connections | Label each transition. Point the arrow at the receiving object. |
| Focus | Highlight one command part, line or connection in blue `#2f5a94`. Pair it with a heavier stroke or a bar on `#e3ebf7` so it stays clear in grayscale. |

Use [worksheet.py](worksheet.py) for new figures. The [console kit](kit.py) remains available for existing recipes.

Check the PNG at 320 px wide and in the desktop lesson panel. Check every arrowhead, character, machine name and port against the lab. If text crowds the edge, shorten it or split the figure. Use alt text that explains what changes or where the request goes.
