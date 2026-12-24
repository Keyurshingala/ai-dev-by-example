---
title: Let the agent work while your laptop is closed
tool: Antigravity
summary: Run Antigravity on Google's computers, so a long task keeps going after you close your laptop.
new: Remote Agents now work on every personal Google plan, including the free one (December 22, 2026).
doc: https://antigravity.google/docs/remote-agents/
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Antigravity: let the agent work while your laptop is closed

## What it is

Normally the agent runs on your computer. If you close the lid, it stops. A remote agent runs on a computer at Google instead. You can start a task on your laptop, close it, and read the result on your phone.

## How to start

1. Open [antigravity.google.com](https://antigravity.google.com/), or open the app and change **This Computer** to **Remote** in the message box.
2. Make a new project, choose **Remote**, then **Add Resource**, and pick your GitHub repository.
3. Send your task.

## Real examples

### 1. Fix a bug from your phone

A user reports a bug while you are on the bus. Open the Antigravity app on your phone, choose **Remote**, pick the repository and branch, and send:

```text
The login button does nothing when the email field is empty. Find out why, fix it and add a test. Then show me the changes.
```

Your phone gets an alert when the agent needs you or has finished. The app needs Android 14 or iOS 26, or newer.

### 2. Give a slow laptop a big job

Your laptop is old, and the full test suite makes it freeze. Start a remote session from the terminal:

```bash
agy --remote-agent
```

Then send the task:

```text
Run the full test suite. Group the failures by cause and tell me which cause to fix first.
```

### 3. Install your tools automatically

Every remote conversation starts on a clean computer. Without help, the agent installs your packages again and again. Add this file to your repository as `.agents/environment.json`:

```json
{
  "install": "npm ci"
}
```

Use your own install command in place of `npm ci`. If you are not sure what to write, type `/env-setup` and let the agent work it out.

## Watch out

- **It does not ask before running commands.** The default setting is Always proceed (Turbo). To be asked before sensitive actions, choose **Request Review** in **Settings > Permissions**.
- **Do not put API keys in your code.** Save them as **Network secrets** in the project settings. The agent can then use a key without seeing it.
- **Schedules are separate.** The free plan includes remote agents but not cloud schedules.

## Official docs

- [Remote Agents](https://antigravity.google/docs/remote-agents/)
- [Changelog](https://antigravity.google/docs/changelog/)
