---
name: ai-dev-by-example
description: "Short guides to new features in AI coding tools, each checked against the official docs, with examples to copy. Use when someone asks about one of these tools or wants to set up one of its features, because the feature may be newer than your training data. Covers: Antigravity, Claude API, Claude Code, Codex, GitHub, GitHub Copilot, OpenAI Agents SDK, Vercel."
---

# AI Dev by Example

1. Find the feature in the table and read its page before you answer.
2. Copy commands, settings and file names exactly as they are written there.
3. Change the example to fit the user's project, and tell them the points under "Watch out" that apply to them.
4. If a page and the official docs disagree, trust the docs. The links are at the end of each page.

If the feature is not in the table, say so and check the official docs. Do not guess a command.

<!-- guides:start -->
| Tool | Feature | Page |
| --- | --- | --- |
| OpenAI Agents SDK | Steer an active agent run: Send updates or corrections to an agent while it is already running. | [guides/openai-agents-run-input-queue.md](guides/openai-agents-run-input-queue.md) |
| Antigravity | Let the agent work while your laptop is closed: Run Antigravity on Google's computers, so a long task keeps going after you close your laptop. | [guides/antigravity-remote-agents.md](guides/antigravity-remote-agents.md) |
| Antigravity | Run an agent on a schedule: Give Antigravity a task and a time, and it does the task every day or week without you. | [guides/antigravity-automations.md](guides/antigravity-automations.md) |
| Claude API | Continue a long answer that got cut off: When a long answer hits a limit, continue from the same point instead of starting again. | [guides/claude-api-resumable-messages.md](guides/claude-api-resumable-messages.md) |
| Claude Code | Limit what Claude's commands can touch: Put a fence around the shell commands Claude runs, so a mistake stays inside your project folder. | [guides/claude-code-sandbox.md](guides/claude-code-sandbox.md) |
| Codex | Use Codex inside your own scripts: Run Codex as one terminal command, so scripts and other tools can use its answer. | [guides/codex-exec.md](guides/codex-exec.md) |
| GitHub | Use a GitHub App without storing its private key: Let a GitHub Actions workflow act as your GitHub App, with no private key saved in secrets. | [guides/github-app-without-private-key.md](guides/github-app-without-private-key.md) |
| GitHub Copilot | Let Copilot chain tool calls with code: Copilot writes and runs a short script to make several tool calls in one turn, which saves time and tokens. | [guides/github-copilot-programmatic-tool-calling.md](guides/github-copilot-programmatic-tool-calling.md) |
| Vercel | Read and change drive files without a sandbox: Read, upload, and update files in an agent storage drive directly, without keeping a sandbox virtual machine running. | [guides/vercel-drives-files.md](guides/vercel-drives-files.md) |
<!-- guides:end -->
