# Lesson design

How a TiroBox lesson is written and drawn. Follow it unless the author gave their own structure.

A lesson is a guided read. The prose teaches and carries every command; the student types along in the terminal beside it. Tasks are checkpoints that only confirm a step happened. Clear, simple text beats complete text.

Start from [Back up a note](examples/back-up-a-note/lab.md). It works as written. Run `tiro lab new <slug>` or copy the example into a new lesson folder and set its slug. Adapt the story, commands, expected output and checks as a unit. The longer examples [Meet the shell](examples/meet-the-shell/lab.md) and [Move around](examples/move-around/lab.md) show how to teach a new tool across several sections.

## Lesson template

1. Fill in the title, short description, objectives and estimated length. Set the machine, session time and a check for each task ID. Use `mode: lesson`.
2. Open with a concrete goal in one or two sentences. Give the learner a reason to care about the result.
3. Walk through an example. Introduce the idea when it becomes useful, give a runnable command and explain the result. Put a diagram where the reader needs to follow a relationship.
4. Let the learner apply the same idea to a new case. Specify the result and how to verify it. Put the full solution in one hint on the final checkpoint.
5. Close with `## Commands in this lesson`, one ungraded `::details{summary="Go further"}` experiment and `## Recap`. Give two concrete takeaways and one unanswered **Ask yourself:** question about a changed situation.

Use the section names that suit the problem. Context, action, observation and explanation can share a paragraph. A fully guided introduction may omit the hint. In a capstone each independent problem can have its own hint.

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
- Draw the parts of a command when their order or grouping is hard to see.

## Writing

Write as an experienced colleague working alongside the learner. Use “you”, natural contractions and short paragraphs. Vary the rhythm. A practical reason to do the next step usually supplies enough context.

After a command, point to something the learner can check. Explain a surprising result where it occurs. If a command prints nothing, say where its output went and how to check it.

| Avoid | Prefer |
|---|---|
| “Straight back to the prompt? That's what we wanted.” | “The prompt returns without printing the time. `>` sent it to `~/note.txt`. Read the file with `cat ~/note.txt`.” |
| “Great job! You did it!” | “The backup still says ``Meet at noon`` after you changed the note.” |

Save questions for a prediction, investigation or decision. Give the learner space to answer. Cut canned praise, imaginary reactions, product pitches and repeated instructions. Keep explanations and troubleshooting beside the relevant command. The checkpoint records evidence.

- Everyday words: folder, go to, shows, means. Bold a term once, then say plainly what it is.
- Short paragraphs. No bullet lists in the body.
- Single backticks for what the student types: it copies on a click. Double backticks for output, errors, usage patterns and commands shown but not meant to be run.
- Runnable values in commands, never `<placeholders>`. A value that changes every session (a PID) goes in prose as a usage pattern (``kill PID``); tell the student to type their own.
- Every command in a `sh` block has a `#` comment line above it saying what it does.
- A file's contents go in a file block, not a `sh` block: ```` ```text title=stamp.sh ```` (or the file's language).
- A command that fails on purpose: the sentence before says "This one fails on purpose"; its comment stays plain; a `::note{kind="warning"}` under it names the error and why.
- With two or more machines, say which machine each step runs on: "On [web](tab:web), ...".
- No dash separators.
- Estimate the time from a trial run. Split a long lesson where a second goal begins.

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
- Only when the learning goal is to run a particular command and there is no observable result, check the shell history, `/home/student/.zsh_history`, written as each command runs. Match with `(^|;)`, for example `grep -qE '(^|;) *date +(-u|--utc)' /home/student/.zsh_history`.
- Hints: none on steps the prose already walks through; one on the open-ended checkpoint, and it is the answer.
- A passed checkpoint is not checked again, so a later step may undo what an earlier check saw.
- `pgrep -f word` in a check matches the check itself. Match the process name (`pgrep -x spinner`), the user (`-u student`) or the line's start (`'^sleep 600'`).

## The commands table

Include the commands the learner used. Add another reference table only if it helps them continue independently.

```markdown
| Command | What it does | Manual |
|---|---|---|
| `pwd` | shows the folder you are in | [pwd](https://manpages.debian.org/pwd.1) |
```

Manual links: `https://manpages.debian.org/<name>.<section>` for programs; the zsh manual for shell builtins (`cd`, `history`).

## Diagrams

Use the [lesson diagram system](diagrams/README.md) and [copyable drawing template](diagrams/example.py). Show one relationship the student needs to see. If a sentence explains it just as well, skip the picture.

- Use a light wireframe. Pick `command` to label a command, `wireframe` to connect files, terminals or browsers, and `route` for a network path.
- Draw the objects learners see. Label each connection and highlight one line, command part or arrow in blue. Keep the highlighted item clear in grayscale.
- Use the bundled Geist fonts and 400-unit canvas. Keep the plain slab ground so a figure stands apart from the lesson text and command blocks. Name its parts by the [naming rules](diagrams/README.md#name-the-parts). Verify the PNG at 320 px and in a desktop lesson panel. Split crowded figures.
- Keep filenames stable. Use a short sentence for alt text that explains the result without relying on color. Avoid square brackets in alt text.
- Keep code examples runnable even if the diagram is unavailable. Include only the referenced PNGs in `static/`.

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
