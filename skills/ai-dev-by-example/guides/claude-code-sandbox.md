---
title: Limit what Claude's commands can touch
tool: Claude Code
summary: Put a fence around the shell commands Claude runs, so a mistake stays inside your project folder.
new: Sandboxed commands can no longer read saved SSH and cloud logins by default (version 2.1.341, December 9, 2026).
doc: https://code.claude.com/docs/en/sandbox-setup
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Claude Code: limit what Claude's commands can touch

## What it is

Claude runs shell commands to install packages, run tests and more. Normally those commands can change any file that you can change. A sandbox is a fence around them. Inside the fence, commands can write only to your project folder and a temporary folder. Claude Code can also ask you before a command connects to a new website.

The sandbox is off until you turn it on.

## How to start

1. On macOS, there is nothing to install. On Ubuntu or WSL2, run `sudo apt-get install bubblewrap socat` and restart Claude Code.
2. Start Claude Code in your project and type `/sandbox`.
3. Choose a mode and press Enter.

## Real examples

### 1. Answer fewer permission questions

You approve the same safe test commands all day. Open the sandbox menu:

```text
/sandbox
```

Pick **Sandbox commands, with auto-allow**. Claude Code now approves most sandboxed commands for you, and the fence still limits them. This helps in the Manual permission mode, where Claude Code asks you first.

### 2. Hide your tokens

Your npm login and your GitHub token are on the same computer as your code. Add this to `~/.claude/settings.json`:

```json
{
  "sandbox": {
    "enabled": true,
    "credentials": {
      "files": [{ "path": "~/.npmrc", "mode": "deny" }],
      "envVars": [{ "name": "GITHUB_TOKEN", "mode": "deny" }]
    }
  }
}
```

Commands in the sandbox can no longer read either one.

### 3. Allow only the websites your project needs

Your project downloads packages from npm and nothing else. This setting allows npm and refuses every other site without asking:

```json
{
  "sandbox": {
    "enabled": true,
    "network": {
      "allowedDomains": ["registry.npmjs.org"],
      "strictAllowlist": true
    }
  }
}
```

## Watch out

- **A blocked command can run again outside the fence.** In auto mode, this can happen without asking you. To stop it, type `/sandbox` and turn on **Strict sandbox mode**.
- **It protects you from mistakes, not from attackers.** For code you don't trust, run Claude Code in a container or a virtual machine.
- **It covers shell commands only.** Claude's own Read tool can still open a file. Add a `Read` deny rule to block that too.
- **On Windows you need WSL2.** The sandbox does not run on Windows directly.

## Official docs

- [Set up Bash sandboxing](https://code.claude.com/docs/en/sandbox-setup)
- [Bash sandboxing overview](https://code.claude.com/docs/en/sandboxing)
- [Changelog](https://code.claude.com/docs/en/changelog)
