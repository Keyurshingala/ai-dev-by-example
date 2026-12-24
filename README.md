# AI Dev by Example

**New AI coding features, explained in simple English. One page each, with real examples you can copy.**

[![Stars](https://img.shields.io/github/stars/Keyurshingala/ai-dev-by-example?style=flat-square)](https://github.com/Keyurshingala/ai-dev-by-example/stargazers)
[![Last update](https://img.shields.io/github/last-commit/Keyurshingala/ai-dev-by-example?style=flat-square&label=last%20update)](https://github.com/Keyurshingala/ai-dev-by-example/commits/main)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)

AI coding tools change every week, and their docs are long. Each page here says what a feature does, shows 2 or 3 real examples, and links to the official docs.

For example, this one line makes Antigravity check your pull requests every weekday morning:

```text
/automation every weekday at 9:30am, list the open pull requests in this repository that are waiting for my review or have failing checks. Put the oldest first.
```

[Read that page](skills/ai-dev-by-example/guides/antigravity-automations.md), or pick another one below.

## Guides

<!-- guides:start -->
| Guide | Tool | What it does | Checked | Tried |
| --- | --- | --- | --- | --- |
| [Let the agent work while your laptop is closed](skills/ai-dev-by-example/guides/antigravity-remote-agents.md) | Antigravity | Run Antigravity on Google's computers, so a long task keeps going after you close your laptop. | 2026-12-24 | Not yet |
| [Run an agent on a schedule](skills/ai-dev-by-example/guides/antigravity-automations.md) | Antigravity | Give Antigravity a task and a time, and it does the task every day or week without you. | 2026-12-24 | Not yet |
| [Continue a long answer that got cut off](skills/ai-dev-by-example/guides/claude-api-resumable-messages.md) | Claude API | When a long answer hits a limit, continue from the same point instead of starting again. | 2026-12-24 | Not yet |
| [Limit what Claude's commands can touch](skills/ai-dev-by-example/guides/claude-code-sandbox.md) | Claude Code | Put a fence around the shell commands Claude runs, so a mistake stays inside your project folder. | 2026-12-24 | Not yet |
| [Use Codex inside your own scripts](skills/ai-dev-by-example/guides/codex-exec.md) | Codex | Run Codex as one terminal command, so scripts and other tools can use its answer. | 2026-12-24 | Not yet |
| [Use a GitHub App without storing its private key](skills/ai-dev-by-example/guides/github-app-without-private-key.md) | GitHub | Let a GitHub Actions workflow act as your GitHub App, with no private key saved in secrets. | 2026-12-24 | Not yet |
| [Let Copilot chain tool calls with code](skills/ai-dev-by-example/guides/github-copilot-programmatic-tool-calling.md) | GitHub Copilot | Copilot writes and runs a short script to make several tool calls in one turn, which saves time and tokens. | 2026-12-24 | Not yet |
<!-- guides:end -->

**Checked** is the last day we compared the page with the official docs. **Tried** is the day a person ran the examples.

If a page saves you time, star the repo so you can find it again.

## Give these guides to your coding agent

Your agent may not know about features that came out after it was trained. Install the guides as a skill, and it can read the right page when you ask:

```bash
npx skills add Keyurshingala/ai-dev-by-example
```

This works with Claude Code, Codex, Antigravity, Cursor and other tools that support [Agent Skills](https://agentskills.io). To get new pages later, run `npx skills update`.

## How a page is made

1. Every morning, an AI agent reads the new entries on 50 official pages, such as changelogs and release notes. They are listed in [sources.json](sources.json).
2. It looks at what readers ask for in this repository's issues, and saves a short summary in [audience.json](audience.json). The summary has no names or personal data.
3. It picks one useful feature and reads the official docs for it. If the docs don't explain the feature yet, it waits.
4. It writes one short page, or updates an old one.
5. A person reviews the page before it is published. The agent saves what it learns from the review in [LESSONS.md](LESSONS.md), and a person approves each lesson too.

Readers help to choose the topic, but only the official docs decide what is true. The agent's full instructions are in [AGENTS.md](AGENTS.md).

## Help

Found a mistake, or want a feature explained? [Open an issue](https://github.com/Keyurshingala/ai-dev-by-example/issues/new). If someone already asked for it, add a 👍 to that issue, because the agent counts reactions.

## Star history

[![Star history chart](https://api.star-history.com/chart?repos=Keyurshingala/ai-dev-by-example&type=date)](https://www.star-history.com/?repos=Keyurshingala%2Fai-dev-by-example&type=date)

## License

[MIT](LICENSE)
