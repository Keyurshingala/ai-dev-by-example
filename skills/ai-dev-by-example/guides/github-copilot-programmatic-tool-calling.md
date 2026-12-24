---
title: Let Copilot chain tool calls with code
tool: GitHub Copilot
summary: Copilot writes and runs a short script to make several tool calls in one turn, which saves time and tokens.
new: Programmatic tool calling is in public preview across Copilot CLI, the app, and VS Code (December 10, 2026).
doc: https://docs.github.com/en/copilot/concepts/prompting-and-context/programmatic-tool-calling
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# GitHub Copilot: let Copilot chain tool calls with code

## What it is

Usually Copilot makes one tool call at a time. It sends the result back to the AI model, and the model picks the next step. Each step takes a full round trip to the server.

With programmatic tool calling, the model writes a short JavaScript program instead. Copilot runs that program locally in a safe runner. The program calls each tool, passes data between them, and returns one final answer. This saves time and keeps unneeded text out of your chat.

## How to start

Turn the feature on in your tool:

1. **Copilot CLI:** in an active session, type `/settings programmaticToolCalling on` and press Enter.
2. **VS Code:** open Settings (`Ctrl+,` or `Cmd+,`), search for `programmaticToolCalling`, and check the box.
3. **GitHub Copilot app:** open Settings, search for `programmatic`, and switch on **Programmatic tool calling**.

## Real examples

### 1. Find broken links in documentation

You have dozens of markdown files and need to find links to files that do not exist. A normal prompt checks files one by one. Ask Copilot to use a program:

```text
Use a program to check every Markdown file in this repository for links to local files that do not exist. List only the broken links.
```

Copilot writes a short program that scans the files, tests each path, and returns the broken links in one reply.

### 2. Find the last person who commented on open bugs

You want to triage issues without reading every comment into your chat context. Send this prompt:

```text
Use a program to list the open issues labeled "bug" in this repository, and for each one, tell me who commented most recently.
```

The program fetches the issues, pulls the last comment for each one, and prints a compact summary.

### 3. Save the setting for Copilot CLI

To keep the feature on across every terminal session, save it in your personal settings file. Add this to `~/.copilot/settings.json`:

```json
{
  "programmaticToolCalling": true
}
```

Restart Copilot CLI or run `/restart` to apply the change.

## Watch out

- **You need a paid plan.** The preview is available on all paid Copilot subscriptions.
- **Every prompt carries small overhead.** Copilot adds the `run_program` tool definition to every turn while the setting is on.
- **Tool calls inside code still need approvals.** If a tool call needs your permission, Copilot asks you before running it.
- **Programs cannot ask questions or call subagents.** The code can only call tools that are already available in the session.
- **Use it for repetitive work.** For simple one-step questions, direct tool calls are faster.

## Official docs

- [Programmatic tool calling for GitHub Copilot](https://docs.github.com/en/copilot/concepts/prompting-and-context/programmatic-tool-calling)
- [Announcement](https://blog.github.com/changelog/2026-12-10-programmatic-tool-calling-in-github-copilot/)
- [Use tools with agents in Visual Studio Code](https://code.visualstudio.com/docs/agents/run/tools)
