---
kind: Lab
slug: tirobox-move-around-the-linux-file-system
title: "Move around the Linux file system"
description: "Find your way through a Linux machine with pwd, ls and cd, and tell an absolute path from a relative one."
topics: [linux, shell]
length: 25m
objectives:
  - "Move between folders with `cd`"
  - "Make a folder and copy a file into it"
  - "Save a folder listing in a file"
mode: lesson
ttl: 45m

machines:
  - name: box
    image: debian-12:6.1.167
    resources: {cpus: 1, mem: 256MiB}

tasks:
  make-notes:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      test -d /home/student/projects/notes
  copy-hostname:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      cmp -s /etc/hostname /home/student/projects/notes/hostname
  list-logs:
    machine: box
    auto: 2s
    timeout: 3
    script: |
      f=/home/student/projects/notes/logs.txt
      test -s "$f"
      for name in $(ls /var/log); do grep -qF "$name" "$f" || exit 1; done
---

# Move around the Linux file system

In this lesson you'll learn how Linux keeps its files, and use commands to
move around them and make folders.


## The file system

Linux keeps all its files in one tree. The top of the tree is `/`. Every
folder sits somewhere below it.

![The file tree on box: / holds etc, home and var; you start in /home/student, known as ~.](static/tree.png)

Your own folder is `/home/student`. This is your **home folder**. You start
here every time you log in. The shell also calls it `~`, which is shorter to
type.

## Where you are

`pwd` shows the folder you are in. It needs no options or arguments:

```sh
# show where you are
pwd
```

It prints ``/home/student``, your home folder.

`ls` lists what is inside a folder. To list a folder, give it as the
argument: ``ls folder``. Leave the argument out to list the folder you are
in:

```sh
# list what is here
ls
```

It prints nothing, because your home folder is empty.

## Make folders

`mkdir` makes a folder. Give it the name of the folder to make:
``mkdir folder``.

```sh
# make a folder called projects
mkdir projects
# list again to see it
ls
```

You didn't say where to put `projects`, so the shell made it in the folder
you are in. A path like this is **relative**. It starts from where you are.

Folders can sit inside other folders. To make `notes` inside `projects`,
give the path `projects/notes`. If a folder on the way is missing, `mkdir`
stops with an error. The option `-p` makes any missing folders too:

![Reading mkdir -p projects/notes: mkdir makes a folder, -p also makes the folders above it, projects/notes is the folder to make.](static/cmd-mkdir.png)

```sh
# make notes inside projects
mkdir -p projects/notes
```

::task{id="make-notes" title="Checkpoint: your notes folder" passes_when="the folder `~/projects/notes` exists"}
Your home folder has a `projects` folder with `notes` inside it.

::done
`~/projects/notes` exists.
::
::

## Absolute and relative paths

A path that starts with `/` is **absolute**. It points to the same place no
matter where you are. For example, `/etc/hostname` always means the file that
holds this machine's name.

![Reading /home/student/projects/notes: root, your home folder, and the folders you made.](static/anatomy.png)

`cd` moves you to another folder: ``cd folder``. Use `cd /` to go to the
top, `cd ..` to go up one folder, and `cd` on its own to go home.

![Moving with cd from notes: cd .. goes up to projects, cd goes home to student, cd / goes to the top.](static/cd-moves.png)

Go to the top now:

```sh
# go to the top of the tree
cd /
# check where you are
pwd
```

It prints ``/``.

## Copy a file

`cp` copies a file. Give it two arguments: the file to copy, then where the
copy goes: ``cp source destination``.

![Reading cp /etc/hostname ~/projects/notes/hostname: cp copies a file, /etc/hostname is the file to copy, the second path is where the copy goes.](static/cmd-cp.png)

```sh
# copy the name file into your notes folder
cp /etc/hostname ~/projects/notes/hostname
```

This works from anywhere, because both paths are absolute. `~` always means
`/home/student`.

Now try the same copy with relative paths. This one fails on purpose:

```sh
# the same copy, with relative paths
cp etc/hostname projects/notes/hostname
```

::note{kind="warning"}
It fails with ``No such file or directory``. You are in `/`, so the shell
looks for `/projects/notes`. That folder doesn't exist.
::

![You are in /: ~/projects/notes means /home/student/projects/notes, which exists; projects/notes means /projects/notes, which doesn't.](static/why-fails.png)

When you see this error, check where you are with `pwd`, or use the full path
that starts with `/`. Then go back home:

```sh
# go back to your home folder
cd
```

::task{id="copy-hostname" title="Checkpoint: the copied name file" passes_when="`~/projects/notes/hostname` is a copy of `/etc/hostname`"}
Your notes folder has a copy of `/etc/hostname` called `hostname`.

::done
`~/projects/notes/hostname` matches `/etc/hostname`.
::
::

## Put it together

Linux keeps its logs in `/var/log`. You can list a folder without going into
it: ``ls /var/log``.

To save what a command prints, add `>` and a file name. For example,
``ls /var/log > list.txt`` saves the list to `list.txt`.

![Saving output with >: ls /var/log prints to the screen; ls /var/log > list.txt writes the list into the file list.txt.](static/redirect.png)

Now save the list of names in `/var/log` to a file called `logs.txt` in your
notes folder. Pick the paths yourself.

::task{id="list-logs" title="Checkpoint: the log listing" passes_when="`~/projects/notes/logs.txt` lists everything in `/var/log`"}
`~/projects/notes/logs.txt` lists every name in `/var/log`.

::hint
Use full paths so it works from anywhere: `ls /var/log > ~/projects/notes/logs.txt`
::
::done
`logs.txt` lists every name in `/var/log`.
::
::

## Commands in this lesson

| Command | What it does | Manual |
|---|---|---|
| `pwd` | shows the folder you are in | [pwd](https://manpages.debian.org/pwd.1) |
| `ls` | lists a folder | [ls](https://manpages.debian.org/ls.1) |
| `cd` | moves you to another folder | [cd](https://www.gnu.org/software/bash/manual/html_node/Bourne-Shell-Builtins.html) |
| `mkdir` | makes a folder | [mkdir](https://manpages.debian.org/mkdir.1) |
| `cp` | copies a file | [cp](https://manpages.debian.org/cp.1) |

Other commands worth knowing:

| Command | What it does | Manual |
|---|---|---|
| `mv` | moves or renames a file | [mv](https://manpages.debian.org/mv.1) |
| `rm` | deletes a file | [rm](https://manpages.debian.org/rm.1) |
| `cat` | prints a file | [cat](https://manpages.debian.org/cat.1) |
| `tree` | draws a folder as a tree | [tree](https://manpages.debian.org/tree.1) |

::details{summary="Go further"}
Run `tree ~` to see your home folder drawn as a tree. Then run `ls -la ~`.
Some names start with a dot. These are hidden files, like your shell's
settings. Nothing here is checked, and looking doesn't change anything.
::

## Recap

- `pwd` shows where you are. A relative path like `projects/notes` starts from there.
- An absolute path starts with `/` and works from anywhere.

**Ask yourself:** you are in `/tmp` and run `cat notes/logs.txt`. Which file
does the shell look for? Why might it not be there?
