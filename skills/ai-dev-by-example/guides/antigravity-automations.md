---
title: Run an agent on a schedule
tool: Antigravity
summary: Give Antigravity a task and a time, and it does the task every day or week without you.
new: Automations can continue in the same conversation instead of starting fresh each time (December 3, 2026).
doc: https://antigravity.google/docs/commands/automation/
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Antigravity: run an agent on a schedule

## What it is

An automation is a task that Antigravity repeats for you. You write the task once in normal words. You also say when it should run, like "every Monday at 9am". Antigravity then starts the agent at that time and gives you the result.

## How to start

1. Type `/automation` in the message box, followed by the task and the time.
2. Answer the short questions the agent asks.
3. Say yes when it offers a test run. This saves the permissions the task needs.
4. Open the **Automations** tab and turn it on. New automations start paused.

## Real examples

### 1. Know which pull requests need you

You lead a small team. Each morning you open many tabs to see who is waiting for you.

```text
/automation every weekday at 9:30am, list the open pull requests in this repository that are waiting for my review or have failing checks. Put the oldest first.
```

You start the day with one short list.

### 2. Keep an Android app up to date

Your app's libraries get old, and nobody remembers to look.

```text
/automation every Friday at 4pm, check the Gradle dependencies in this project for newer stable versions. For each one, show the current version, the new version and a link to the release notes. Do not change any files.
```

The last sentence matters. It keeps this task a report, not an edit.

### 3. Find broken tests before your team does

```text
/automation every night at 11pm, run the unit tests. If any fail, name each failed test and explain the likely cause. Do not fix anything.
```

## Watch out

- **Your computer must be on** for an automation that runs on your computer. Automations in the cloud run even when it is off, but they need Google AI Pro, Google AI Ultra or a paid work plan.
- **Skipping the test run can break the first real run.** Commands you have not approved are refused, because nobody is there to say yes.
- **It uses the Flash model by default.** For harder work, open the automation and pick Pro.

## Official docs

- [Automation command](https://antigravity.google/docs/commands/automation/)
- [Which plans include cloud automations](https://antigravity.google/docs/remote-agents/#automations-and-swarm)
