---
kind: Lab
slug: tirobox-meet-the-shell
title: "Meet the shell"
description: "Learn what the shell is, run your first commands, and read a command's manual."
topics: [linux, shell]
length: 25m
objectives:
  - "Run a command and read what it prints"
  - "Change what a command does with an option"
  - "Open a command's manual with `man`"
mode: lesson
ttl: 45m

machines:
  - name: box
    image: debian-12:6.1.167
    resources: {cpus: 1, mem: 256MiB}

# zsh writes each command to the history file as it runs (inc_append_history in
# every base image), so the checks read what the student actually typed
tasks:
  first-command:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      grep -qE '(^|;) *whoami *$' /home/student/.zsh_history
  use-option:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      grep -qE '(^|;) *date +(-u|--utc)' /home/student/.zsh_history
  read-manual:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      grep -qE '(^|;) *(man +date|date +--help)' /home/student/.zsh_history
---

# Meet the shell

In this lesson you'll learn what the shell is, run your first commands, and
find out how to read a command's manual.


## What Linux is

Linux is the system that runs this machine. It starts programs, keeps your
files, and talks to the network. Most servers and cloud machines run Linux.

## What the shell is

You talk to Linux through the **shell**. The shell is a program that reads
the command you type, runs it, and shows you what it printed. The terminal on
the right shows a shell.

![How the shell works: you type date in the terminal, the shell passes it to Linux, which runs it, and the terminal shows the output and the prompt again.](static/shell-loop.png)

The line that ends in `❯` is the **prompt**. When you see it, the shell is
waiting for you.

![Reading the prompt student@box ~ ❯: student is you, box is this machine, ~ is the folder you are in, ❯ means the shell is waiting.](static/prompt.png)

Run your first command. `whoami` prints the name you are logged in as:

```sh
# show who you are
whoami
```

It prints ``student``. That is you.

::task{id="first-command" title="Checkpoint: your first command" passes_when="you ran `whoami`"}
You ran `whoami` in the terminal.

::done
You ran your first command.
::
::

## What a command is

A command is one line you type, then press Enter. It can have three kinds of
parts.

![Reading ls -l /var/log: ls is the command and lists a folder, -l is an option that shows details, /var/log is the argument, the folder to list.](static/cmd-ls.png)

The **command** comes first. It is the program to run. An **option** changes
how the command works. Options start with `-`. An **argument** is what the
command works on, like a folder or a word.

Try each part. `date` shows the date and time. The option `-u` shows the same
time in UTC, the time zone servers use. `echo` prints the argument you give
it:

```sh
# show the date and time
date
# the same time, in UTC
date -u
# print the word you give it
echo hello
```

On this machine both dates look the same. Its clock already runs in UTC.

::task{id="use-option" title="Checkpoint: a command with an option" passes_when="you ran `date -u`"}
You ran `date` with the `-u` option.

::done
You used a command with an option.
::
::

## Reading the manual

Every command has a manual. `man` shows it. Give it the command's name:
``man command``.

```sh
# open the manual for date
man date
```

The manual opens in a viewer. Most manuals have the same parts:

![Reading the manual for date: NAME says what the command is, SYNOPSIS how to type it, DESCRIPTION what it does, and each option is explained below it. Space shows the next page, /word searches, n jumps to the next match, q quits.](static/man-date.png)

The options of `date` are listed under DESCRIPTION. To find `-u`, press `/`,
type `-u`, and press Enter. The first match is in SYNOPSIS. Press `n` to jump
to the next one, where `-u` is explained. Press `q` when you're done.

For a short version, most commands also print a help page with `--help`, like
`date --help`.

::task{id="read-manual" title="Checkpoint: the manual for date" passes_when="you opened `man date` or `date --help`"}
You opened the manual for `date`.

::done
You can look up any command's manual.
::
::

## Commands in this lesson

| Command | What it does | Manual |
|---|---|---|
| `whoami` | shows the name you are logged in as | [whoami](https://manpages.debian.org/whoami.1) |
| `date` | shows the date and time | [date](https://manpages.debian.org/date.1) |
| `echo` | prints what you give it | [echo](https://manpages.debian.org/echo.1) |
| `man` | shows a command's manual | [man](https://manpages.debian.org/man.1) |

Other commands worth knowing:

| Command | What it does | Manual |
|---|---|---|
| `clear` | clears the screen | [clear](https://manpages.debian.org/clear.1) |
| `history` | lists the commands you ran | [history](https://zsh.sourceforge.io/Doc/Release/Shell-Builtin-Commands.html) |
| `exit` | closes the shell | [exit](https://zsh.sourceforge.io/Doc/Release/Shell-Builtin-Commands.html) |

::details{summary="Go further"}
Press the Up arrow. The shell shows the last command you ran, so you can run
it again without typing it. Then run `history` to see every command so far.
Nothing here is checked.
::

## Recap

- The shell reads the command you type and runs it.
- A command can have options, which start with `-`, and arguments, which say what to work on.

**Ask yourself:** in `date -u`, which part is the command and which is the
option? Where would you look to find out what `-u` does?
