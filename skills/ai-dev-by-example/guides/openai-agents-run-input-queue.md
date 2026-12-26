---
title: Steer an active agent run
tool: OpenAI Agents SDK
summary: Send updates or corrections to an agent while it is already running.
new: RunInputQueue lets you steer or add input to an active agent run (December 24, 2026).
doc: https://openai.github.io/openai-agents-python/running_agents/#send-input-to-an-active-run
added: 2026-12-25
checked: 2026-12-25
tried: no
---

# OpenAI Agents SDK: steer an active agent run

## What it is

Before, when an agent started running, you had to wait for it to finish. If the user changed their mind, you had to cancel the whole run. Now you can use `RunInputQueue`. A queue is a list that holds items in the order they arrive. It lets you send live messages into a running agent. You can add extra details or steer the agent to fix a mistake right away.

## How to start

1. Install the SDK and create a `RunInputQueue`.
2. Pass it in `run_config` when you start the run:

```python
from agents import Agent, RunInputQueue, Runner

updates = RunInputQueue()
agent = Agent(name="Writer", instructions="Write clear text.")

result = Runner.run_streamed(
    agent,
    "Draft a release note for version 2.0.",
    run_config={"input_queue": updates},
)
```

3. Call `updates.add_input()` or `updates.steer()` while the agent runs.

## Real examples

### 1. Correct an instruction right away

A user asks your agent to send an email at 9 AM. A second later, they realize the meeting is at 10 AM. Use `steer()` to interrupt the active request:

```python
import asyncio
from agents import Agent, RunInputQueue, Runner

async def main():
    updates = RunInputQueue()
    agent = Agent(name="Scheduler", instructions="Schedule calendar events.")

    result = Runner.run_streamed(
        agent,
        "Schedule the team sync for 9 AM tomorrow.",
        run_config={"input_queue": updates},
    )

    # Correct the time before the model finishes
    updates.steer("Change the meeting time to 10 AM tomorrow.")

    async for event in result.stream_events():
        pass

    print(result.final_output)

asyncio.run(main())
```

The runner interrupts the current model call if safe. It repeats the request with your correction included.

### 2. Add extra details without interrupting

The user asks for a summary of a long incident log. While the agent reads the log, the user shares a ticket ID. Use `add_input()` so the agent gets the note on its next turn:

```python
import asyncio
from agents import Agent, RunInputQueue, Runner

async def main():
    updates = RunInputQueue()
    agent = Agent(name="Support", instructions="Analyze incident logs.")

    result = Runner.run_streamed(
        agent,
        "Summarize the outage that started at midnight.",
        run_config={"input_queue": updates},
    )

    # Add extra context for the next turn
    updates.add_input("Include ticket INC-402 in the summary.")

    async for event in result.stream_events():
        pass

    print(result.final_output)

asyncio.run(main())
```

The current step finishes first. Then the runner sends the ticket note to the model.

### 3. Check for leftover messages after the run

If a run stops or hits a turn limit, some queued messages might remain unread. Check `pending_input` after the run:

```python
# Check if any messages were not picked up
remaining = updates.pending_input
if remaining:
    print(f"Messages waiting for next run: {len(remaining)}")
    for message in remaining:
        print(f"- {message}")
```

You can save these leftover messages and send them in the next user turn.

## Watch out

- **Interrupted requests still count toward your turn limit.** When `steer()` interrupts a model call, that call still counts toward `max_turns`.
- **The model provider may bill you for interrupted calls.** Even if an interrupted call did not finish, the provider can still charge for it.
- **Steering does not stop a tool that already started.** If a tool is already running on your server, the SDK lets that tool finish.
- **The queue has size limits.** One queue holds at most 64 messages and 64 kilobytes of text. Exceeding either limit raises a `UserError`.
- **Nested agents do not inherit the queue.** If an agent calls another agent as a tool, that sub-agent does not see the queue.

## Official docs

- [Running Agents](https://openai.github.io/openai-agents-python/running_agents/#send-input-to-an-active-run)
- [OpenAI Agents SDK repository](https://github.com/openai/openai-agents-python)
