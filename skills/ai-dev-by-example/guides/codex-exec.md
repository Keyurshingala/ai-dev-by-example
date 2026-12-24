---
title: Use Codex inside your own scripts
tool: Codex
summary: Run Codex as one terminal command, so scripts and other tools can use its answer.
new: You can set how hard the model thinks with the new --effort option (version 0.180.0, December 23, 2026).
doc: https://learn.chatgpt.com/docs/non-interactive-mode
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Codex: use it inside your own scripts

## What it is

Usually you open Codex and chat with it. With `codex exec`, you give it one task in one command. Codex does the task, prints the final answer and closes. This lets you save the answer to a file or send it to another tool.

## How to start

Open a terminal inside a Git repository and run:

```bash
codex exec "explain what this project does in five short sentences"
```

## Real examples

### 1. Ask why the build failed

An Android build prints hundreds of lines, and the real error is hard to see. Send all of it to Codex:

```bash
./gradlew assembleDebug 2>&1 | codex exec "find the real cause of this build failure and suggest the smallest fix" > build-help.md
```

Codex reads the build output together with your question. The answer is saved in `build-help.md`.

### 2. Write release notes

```bash
codex exec "write release notes for the last 10 commits, for users who are not developers" > release-notes.md
```

Read the file before you publish it.

### 3. Review first, then fix

First ask for a review. Codex can't change your files here, because it is read-only by default.

```bash
codex exec --effort high "review the last commit and list any bugs"
```

`--effort high` asks the model to think harder. It costs more time, so save it for work like this.

If you agree with the list, continue the same session and allow edits:

```bash
codex exec --sandbox workspace-write resume --last "fix the bugs you listed"
```

## Watch out

- **Don't set your API key for a whole CI job.** Other steps in that job could read it. On GitHub, use the official Codex GitHub Action.
- **It works only inside a Git repository.** To run it somewhere else, add `--skip-git-repo-check`.
- **The `--effort` option is very new.** The docs page does not list it yet, but `codex exec --help` does. You need version 0.180.0 or newer.

## Official docs

- [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
- [All codex exec options](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-codex-exec)
- [Changelog](https://learn.chatgpt.com/docs/changelog)
