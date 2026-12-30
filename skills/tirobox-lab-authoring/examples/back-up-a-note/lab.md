---
kind: Lab
slug: tirobox-back-up-a-note
mode: lesson
title: Back up a note
description: Jot down a meeting time in the terminal and keep a copy of the note in case the time changes.
topics: [linux, shell]
length: 15m
ttl: 30m
objectives:
  - "Save a line of text to a file with `>`"
  - "Make a backup with `cp`"

machines:
  - name: station
    image: debian-12:6.1.167
    resources: {cpus: 1, mem: 256MiB}

# Match each check to a checkpoint below by its id. Checks run as root.
tasks:
  write-note:
    machine: station
    auto: 3s
    timeout: 3
    script: |
      test -f /home/student/note.txt
      printf 'Meet at noon\n' | cmp -s - /home/student/note.txt
  back-up:
    machine: station
    auto: 3s
    timeout: 3
    script: |
      cd /home/student
      test -f note.txt
      test -f note.bak
      test ! note.txt -ef note.bak
      printf 'Meet at noon\n' | cmp -s - note.bak
      cmp -s note.txt note.bak
---

# Back up a note

“Can we meet at noon?” You've already got a terminal open, so let's
jot that down and make a copy for later.

## Save the meeting time

Start with `echo`. It prints the words you give it.

```sh
# Print the meeting time
echo 'Meet at noon'
```

You can see ``Meet at noon`` on the screen, but we haven't saved it yet.

Try the same command again with `>` and a file name at the end.
We'll use `~/note.txt`. The `~` stands for your home folder.

Be careful with the file name. If `~/note.txt` already exists,
`>` replaces everything in it.

```sh
# Save the meeting time
echo 'Meet at noon' > ~/note.txt
```

The prompt comes back without showing the meeting time. That's because
`>` sends the output of `echo` to `~/note.txt`.

Use `cat` to read the note back.

```sh
# Read the note
cat ~/note.txt
```

`cat` reads the file and prints ``Meet at noon``.

::task{id="write-note" title="Checkpoint: your note" passes_when="`~/note.txt` contains the single line `Meet at noon`"}
Your note says ``Meet at noon``.

::done
You saved the meeting time in `~/note.txt`.
::
::

## Make a backup

Just as you finish typing, another message comes in. “Can we make it
two instead?”

You could use `>` again, but you'd lose the original time. Let's keep
a copy before we change anything.

`cp` is short for *copy*. In ``cp source destination``, the first path
names the file you're copying. The second tells `cp` where to put the copy.

Copy `~/note.txt` to a new file called `~/note.bak`.
Then use `cat` to see what's in the backup.

::task{id="back-up" title="Checkpoint: your backup" passes_when="`~/note.bak` is a separate copy of the original noon note"}
The note and its backup both say ``Meet at noon``.

::hint
Start with `~/note.txt`, the file you already have. Put `~/note.bak` last.

```sh
# Copy the note to a new file
cp ~/note.txt ~/note.bak
# Read the backup
cat ~/note.bak
```
::
::done
You've got a separate copy in `~/note.bak`.
::
::

## Commands in this lesson

| Command | What it does | Manual |
|---|---|---|
| `echo` | Prints a line of text | [echo](https://manpages.debian.org/echo.1) |
| `cat` | Prints the contents of a file | [cat](https://manpages.debian.org/cat.1) |
| `cp` | Copies a file | [cp](https://manpages.debian.org/cp.1) |

::details{summary="Go further"}
Once both checkpoints pass, change the meeting time to two.
What do you think the backup will say?

```sh
# Change the meeting time
echo 'Meet at two' > ~/note.txt
# Read the note and the backup in order
cat ~/note.txt ~/note.bak
```

`cat` reads the files in the order you gave them. Your note says
``Meet at two``. The backup still says ``Meet at noon``.
::

## Recap

- `>` sent the meeting time to a file. Using it again replaces what's there.
- `cp` gave you a separate copy. You can change the note without changing the backup.

**Ask yourself:** Say you've changed the note to two and you get one
last message. “Actually, noon works after all.” Which file would you
give `cp` first to get the original note back?
