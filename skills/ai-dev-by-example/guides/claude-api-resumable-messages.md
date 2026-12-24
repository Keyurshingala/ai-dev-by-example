---
title: Continue a long answer that got cut off
tool: Claude API
summary: When a long answer hits a limit, continue from the same point instead of starting again.
new: Resumable Messages are in beta (December 22, 2026).
doc: https://platform.claude.com/docs/en/build-with-claude/resumption
added: 2026-12-24
checked: 2026-12-24
tried: no
---

# Claude API: continue a long answer that got cut off

## What it is

Every API request has a limit on length and time. Before, a long answer could stop in the middle of a sentence, and you had to join the pieces yourself. Now the API can pause and give you a token. A token here is a short code that marks where the answer stopped. You send it back, and Claude continues from that point.

## How to start

The easy way is the Python SDK. Add one helper, and it sends the token back for you:

```python
from anthropic import Anthropic, BetaAutoResumeMiddleware

client = Anthropic(middleware=[BetaAutoResumeMiddleware(max_resumes=3)])
```

`max_resumes=3` means it will continue at most three times.

## Real examples

### 1. Write a long document in one go

You want a full user manual, and it is too long for one response. Use the client from above:

```python
with client.beta.messages.stream(
    model="claude-opus-5-6",
    max_tokens=32768,
    messages=[{"role": "user", "content": "Write a complete user manual for our app. Notes: ..."}],
) as stream:
    manual = stream.get_final_message()

print(manual.stop_details)
```

You get one complete message, even if it took several requests. Check `stop_details` to see if it still ended early.

### 2. Do it without the SDK helper

You use another language, or you want full control. Send the beta header `anthropic-beta: resumption-2026-10-08` and switch the feature on in the request body:

```json
{
  "model": "claude-opus-5-6",
  "max_tokens": 32768,
  "messages": [{ "role": "user", "content": "Write a complete user manual for our app." }],
  "resumption": { "type": "enabled" }
}
```

If the answer pauses, the response has a token in `stop_details.resumption`. Add the finished blocks to `messages` as one assistant message. Then send the request again with the token:

```json
"resumption": { "type": "enabled", "token": "PASTE_THE_TOKEN" }
```

### 3. Stop now and finish later

Your nightly job has to end at 6am, but the report is not finished. Save three things: the messages you sent, the finished blocks and the token. Here, `paused` is the response that stopped early.

```python
saved = {
    "messages": messages,
    "finished_blocks": [block.model_dump() for block in paused.content],
    "token": paused.stop_details.resumption.token,
}
```

Continue within 24 hours. After that, the token no longer works.

## Watch out

- **Every request costs money.** When you continue, the earlier output is counted again as input. Always set a limit, like `max_resumes`.
- **Short answers may not get a token.** The feature is made for long ones.
- **It is a beta feature.** It works with Claude Opus 4.8 and with Claude 5 and newer models.

## Official docs

- [Resumable Messages](https://platform.claude.com/docs/en/build-with-claude/resumption)
- [Pricing](https://platform.claude.com/docs/en/build-with-claude/resumption-pricing)
- [Troubleshooting](https://platform.claude.com/docs/en/build-with-claude/resumption-troubleshooting)
