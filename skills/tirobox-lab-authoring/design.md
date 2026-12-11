# Lesson design

How a TiroBox lesson is written and drawn. Follow it unless the author gave their own structure.

A lesson is a guided read. The prose teaches and carries every command; the student types along in the terminal beside it. Tasks are checkpoints that only confirm a step happened. Clear, simple text beats complete text.

Read one of `examples/meet-the-shell/lab.md` or `examples/move-around/lab.md` before writing, and match its shape.

## The lesson, in order

1. Front matter: `kind: Lab`, `slug: tirobox-<title words>`, `title`, one-line `description`, `topics`, `length`, `objectives`, `mode: lesson`, `ttl`, `machines`, `tasks` (the checks).
2. Title (`#`), then one or two sentences on what the student will learn. Nothing else before the first section.
3. Sections (`##`), one idea each, in this order inside:
   - one or two short paragraphs: what it is, why it matters
   - a diagram when there is a structure, a flow or a command with parts
   - each new command: what it does, its usage, the options this lesson uses, the example (see Introducing a command)
   - what the output means, output in double backticks
   - the checkpoint, when the section produced something to check
4. A closing lesson may add one section after its last checkpoint naming what was broken.
5. Commands in this lesson: a table (Command, What it does, Manual), then "Other commands worth knowing:" with a second table.
6. Go further: `::details{summary="Go further"}`, a few sentences, one bounded thing to try, nothing checked.
7. Recap: two bullets on what the student did, then `**Ask yourself:**` and one question. The Recap is the only list in the lesson.

Guidance fades: early sections give every command; the last section teaches the pieces and asks the student to combine them, and its checkpoint is the one with a hint.

## Introducing a command

Explain the command before any option, one short paragraph each step:

```markdown
`mkdir` makes a folder. Give it the name of the folder to make:
``mkdir folder``.

(the plain form, in a sh block)

If a folder on the way is missing, `mkdir` stops with an error. The option `-p`
makes any missing folders too:

![Reading mkdir -p projects/notes: the command, its option and the path](static/cmd-mkdir.png)

(the sh block with the option)
```

- The usage pattern goes in double backticks (not copyable): ``cp source destination``.
- Teach only the options this lesson uses. Say optional parts in words, never as `[brackets]`.
- A command with no options or arguments (`pwd`) gets one sentence, no usage line.
- A main command with options or two arguments gets a `command_parts` diagram.

## Writing

The model sentence: "When you see this error, check where you are with `pwd`, or use the full path that starts with `/`."

- Short sentences, one idea each.
- Everyday words: folder, go to, shows, means. Bold a term once, then say plainly what it is.
- Short paragraphs. No bullet lists in the body.
- Single backticks for what the student types: it copies on a click. Double backticks for output, errors, usage patterns and commands shown but not meant to be run.
- Runnable values in commands, never `<placeholders>`. A value that changes every session (a PID) goes in prose as a usage pattern (``kill PID``); tell the student to type their own.
- Every command in a `sh` block has a `#` comment line above it saying what it does.
- A file's contents go in a file block, not a `sh` block: ```` ```text title=stamp.sh ```` (or the file's language).
- A command that fails on purpose: the sentence before says "This one fails on purpose"; its comment stays plain; a `::note{kind="warning"}` under it names the error and why.
- With two or more machines, say which machine each step runs on: "On [web](tab:web), ...".
- No dash separators.
- 20 to 30 minutes of work. Past that, split it into two lessons.

## Checkpoints

```markdown
::task{id="make-notes" title="Checkpoint: your notes folder" passes_when="the folder `~/projects/notes` exists"}
Your home folder has a `projects` folder with `notes` inside it.

::done
`~/projects/notes` exists.
::
::
```

- Title starts with "Checkpoint:". Body is one line: what is now true. `::done` says what the check established.
- The check passes only on something the student did: it fails on the untouched machine and accepts any correct way there.
- A lesson that makes no files checks the shell history, `/home/student/.zsh_history`, written as each command runs. Match with `(^|;)`, for example `grep -qE '(^|;) *date +(-u|--utc)' /home/student/.zsh_history`.
- Hints: none on steps the prose already walks through; one on the open-ended checkpoint, and it is the answer.
- A passed checkpoint is not checked again, so a later step may undo what an earlier check saw.
- `pgrep -f word` in a check matches the check itself. Match the process name (`pgrep -x spinner`), the user (`-u student`) or the line's start (`'^sleep 600'`).

## The commands table

```markdown
| Command | What it does | Manual |
|---|---|---|
| `pwd` | shows the folder you are in | [pwd](https://manpages.debian.org/pwd.1) |
```

Manual links: `https://manpages.debian.org/<name>.<section>` for programs; the zsh manual for shell builtins (`cd`, `history`).

## Diagrams

Use one wherever a picture is easier than a paragraph: a structure, a flow, a mapping, and every main command with options. Two to seven per lesson.

- The look: dark card `#1f2226`, a short upper-case mono title, green `#82e778` for you, here, the thing to notice; blue `#7b9dc9` for the other thing; red `#ff6b6b` only for wrong.
- Inter for words, JetBrains Mono for code (both in `fonts/`). A label is one to three words.
- Wireframes for anything on a screen: draw the terminal window, not a box saying "terminal".
- PNG only: SVG pictures are refused.
- Alt text says what the diagram shows, in a sentence. No square brackets in alt text: they end the image link.
- The author's logo, if they want it: `use_logo("logo.png")` (PNG or SVG) before drawing puts it top right of every diagram.

The kit, `diagrams/kit.py` (read its docstrings): `command_parts`, `token_parts`, `mapping`, `tree`, `terminal` with `PROMPT` and `step`, and `Diagram` with `box`, `arrow`, `elbow`, `text`, `spans`. Keep a lesson's drawing in a `draw.py` beside its `lab.md` writing SVGs into `static/`, as `diagrams/example.py` does, then:

```sh
# draw, then turn each SVG into a PNG with the kit's fonts
python3 draw.py
sh <skill>/diagrams/render.sh static/*.svg
```

It needs Python 3 and `rsvg-convert` (`brew install librsvg`, `apt install librsvg2-bin`). Without them, tell the author and write the lesson without diagrams.

`command_parts` kinds: `sudo`, `cmd`, `sub` (a subcommand), `opt`, `arg`. JetBrains Mono has no `⋮`; write `...`.

## The lesson machine

The `debian-12` image (other bases differ):

- Debian 12 with systemd, so `systemctl` and `journalctl` work. `man` and `--help` work.
- No `cron`: schedule with systemd timers.
- Has: `sudo`, `ip`, `ping`, `iptables`, `ufw`, `curl`, `wget`, `ps`, `top`, `kill`, `htop`, `less`, `vim`, `nano`, `python3`, `git`, `tmux`, `tree`, `rsync`, `nc`, `jq`, `yq`, `rg`, `fzf`, `batcat`, `fdfind`.
- Lacks unless the lab adds it: `file`, `lsof`, `strace`, `tcpdump`, `dig`.
- User `student`, home `/home/student`, shell zsh, `sudo` with no password, in no extra groups.
- Prompt `student@<machine> <folder> ❯`.
- Machines of one lab reach each other by name. The internet allows ports 80 and 443 only; `ping` to the internet never works.

## Common mistakes

| Mistake | Instead |
|---|---|
| An option explained before its command | What the command does, its usage, then the option |
| Long sentences joined by "so that", "which" | Two or three short sentences |
| Bullet lists in the body | Prose; the Recap is the only list |
| "Go further (5 minutes)" | "Go further" |
| The failure's reason in a command's comment | A plain comment and a warning note |
| A check that passes on the fresh machine | Evidence the student made: a file, a history line, a service state |
| An SVG in `static/` | A PNG from `render.sh` |
| `<folder>` in a command block | A runnable value; the pattern in prose in double backticks |
