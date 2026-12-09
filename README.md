# TiroBox plugin

Write [TiroBox](https://tirobox.com) labs and run your organisation and classes with the agent you already use. The plugin gives your agent three things:

- **The `tirobox` tools**, served by `tiro mcp`: the authoring reference, validation, a private live preview (start, run commands, run checks, open, end), push as a draft, open the draft in Studio, publish, read-only questions about your labs, classes, sessions, people and usage, and the organisation's setup: classes, invitations, join links, assigning labs and courses, exam rules and extra time.
- **The `tirobox-lab-authoring` skill**: how to write a lab that works, and how to prove every check fails before the work and passes after it.
- **The `tirobox-teaching` skill**: how an owner or a teacher sets up a class and follows it.

A lab ends as a draft you review in Studio. Publishing, and every change to your organisation, asks for your approval first and shows what will change. Nothing that takes away (removing people, revoking, deleting, unassigning) is a tool: the agent points you to the page in the web app. The tools never show your credentials to the agent, and name people by username.

## Before you start

1. Install `tiro` v0.13.0 or newer ([other ways](https://docs.tirobox.com/installation/)):

   ```sh
   # download the installer, review it, then run it
   curl --proto '=https' --tlsv1.2 -fsSL https://docs.tirobox.com/install.sh -o install.sh
   sh install.sh
   ```

2. Sign in: `tiro auth login`, then `tiro auth whoami`.
3. Previews and pushes need an organisation that may publish labs, as an owner or a teacher. Every organisation may unless the platform turned it off. Validation works for everyone. Organisation changes need an owner, or a teacher for their own classes.

## Claude Code

```sh
claude plugin marketplace add TiroBox/skills
claude plugin install tirobox@tirobox
```

## Gemini CLI

```sh
gemini extensions install https://github.com/TiroBox/skills
```

## Codex, OpenCode and Cursor

Clone the repository and link the skill where these agents read skills:

```sh
git clone https://github.com/TiroBox/skills ~/tirobox-skills
mkdir -p ~/.agents/skills
ln -s ~/tirobox-skills/skills/tirobox-lab-authoring ~/.agents/skills/tirobox-lab-authoring
ln -s ~/tirobox-skills/skills/tirobox-teaching ~/.agents/skills/tirobox-teaching
```

Then add the server.

Codex:

```sh
codex mcp add tirobox -- tiro mcp
```

OpenCode, in `~/.config/opencode/opencode.json`:

```json
{
  "mcp": {
    "tirobox": { "type": "local", "command": ["tiro", "mcp"] }
  }
}
```

Cursor, in `~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "tirobox": { "type": "stdio", "command": "tiro", "args": ["mcp"] }
  }
}
```

## Try it

In an empty directory, ask your agent:

> Write a TiroBox lab that teaches finding which process listens on port 8080, then prove its checks in a preview.

`skills/tirobox-lab-authoring/examples/` holds a finished lab of that shape.

As an owner or a teacher:

> Make a class called Spring, invite these three addresses into it, and assign the Linux 101 course.

## Checking this repository

`make check` validates every example lab with your `tiro` and parses every manifest.

## Licence

[Apache-2.0](LICENSE).
