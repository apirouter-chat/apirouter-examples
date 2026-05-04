---
title: "DeepSeek API Quickstart with an OpenAI-Compatible Endpoint"
published: false
description: "Call DeepSeek from Python, Node.js, or curl using an OpenAI-compatible API gateway."
tags: ai, python, javascript, openai
canonical_url: https://apirouter.chat/en/blog/how-to-access-deepseek-api
---

# DeepSeek API Quickstart with an OpenAI-Compatible Endpoint

DeepSeek is useful for reasoning, coding, summarization, and agent workflows. The fastest way to test it in an existing application is to use an OpenAI-compatible endpoint: keep the OpenAI SDK, change the base URL, set an API key, and use a DeepSeek model name.

This guide shows a minimal DeepSeek API setup with APIRouter, an OpenAI-compatible API gateway for Chinese AI models.

Repository with runnable examples:

https://github.com/apirouter-chat/apirouter-examples

## What you will build

You will make a chat completion request to DeepSeek with:

- Python
- Node.js
- curl
- the OpenAI SDK interface
- one API key
- one base URL: `https://apirouter.chat/v1`

## Why use an OpenAI-compatible DeepSeek API?

An OpenAI-compatible DeepSeek API lets you reuse familiar SDK code. Instead of rewriting your integration for every provider, you keep the same client shape and change three things:

| Field | Value |
|---|---|
| API key | Your APIRouter API key |
| Base URL | `https://apirouter.chat/v1` |
| Model | `deepseek-ai/DeepSeek-V4-Flash` or `deepseek-ai/DeepSeek-R1` |

That means your first test can stay small. You can measure quality, output length, token usage, retry behavior, and cost before building a larger routing layer.

## Step 1: Get the example repo

Clone the examples:

```bash
git clone https://github.com/apirouter-chat/apirouter-examples.git
cd apirouter-examples
```

Set your API key:

```bash
export APIROUTER_API_KEY="YOUR_API_KEY"
```

## Step 2: Call DeepSeek from Python

Install the OpenAI SDK:

```bash
pip install -r requirements.txt
```

Run the Python example:

```bash
python examples/chat.py
```

Minimal Python code:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["APIROUTER_API_KEY"],
    base_url="https://apirouter.chat/v1",
)

response = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[
        {"role": "system", "content": "You are a concise assistant."},
        {"role": "user", "content": "Write a Python function that checks if a string is a palindrome."},
    ],
    temperature=0.2,
)

print(response.choices[0].message.content)
```

The important part is the `base_url`. The SDK call still looks like a normal OpenAI chat completion request.

## Step 3: Call DeepSeek from Node.js

Install dependencies:

```bash
npm install
```

Run the Node.js example:

```bash
npm run chat
```

Minimal Node.js code:

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.APIROUTER_API_KEY,
  baseURL: "https://apirouter.chat/v1",
});

const response = await client.chat.completions.create({
  model: "deepseek-ai/DeepSeek-V4-Flash",
  messages: [
    { role: "system", content: "You are a concise assistant." },
    { role: "user", content: "Write a JavaScript function that reverses a string." },
  ],
  temperature: 0.2,
});

console.log(response.choices[0].message.content);
```

## Step 4: Call DeepSeek with curl

You can also test the endpoint without a package manager:

```bash
curl https://apirouter.chat/v1/chat/completions \
  -H "Authorization: Bearer $APIROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [
      {
        "role": "user",
        "content": "Explain API routing in three short bullets."
      }
    ]
  }'
```

## Which DeepSeek model should you choose?

Start with `deepseek-ai/DeepSeek-V4-Flash` for most first tests. It is a practical default for low-cost reasoning, coding, and general application prompts.

Use `deepseek-ai/DeepSeek-R1` when the task needs deeper multi-step reasoning and the higher output cost is justified.

| Model | Good first use case |
|---|---|
| `deepseek-ai/DeepSeek-V4-Flash` | Coding, support summaries, general reasoning |
| `deepseek-ai/DeepSeek-R1` | Hard reasoning, analysis, complex planning |

## How to think about DeepSeek API pricing

Do not evaluate DeepSeek pricing from the input price alone. Output length can dominate total cost, especially for reasoning tasks.

For production planning, track:

- prompt tokens
- completion tokens
- retry count
- accepted-answer rate
- model name
- average output length

APIRouter publishes visible planning prices in USD per 1M tokens:

- Live pricing: https://apirouter.chat/en/pricing
- Machine-readable pricing: https://apirouter.chat/pricing.md

Always verify the current price before production rollout.

## Add streaming

Streaming is useful for chat interfaces and long responses:

```python
stream = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[{"role": "user", "content": "Explain API routing in 3 bullets."}],
    stream=True,
)

for event in stream:
    delta = event.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)
```

The full streaming example is in:

```text
examples/streaming.py
```

## Compare DeepSeek with other Chinese AI models

Once your first DeepSeek call works, test the same prompt against other model families. APIRouter uses one OpenAI-compatible client, so model comparison is mostly a model-name change.

Example model names:

| Vendor | Model |
|---|---|
| DeepSeek | `deepseek-ai/DeepSeek-V4-Flash` |
| Qwen | `Qwen/Qwen3-Coder-30B-A3B-Instruct` |
| Kimi | `Pro/moonshotai/Kimi-K2.6` |
| GLM | `Pro/zai-org/GLM-5.1` |
| MiniMax | `MiniMaxAI/MiniMax-M2.5` |

The example repo includes a model switching script:

```bash
python examples/model_switch.py
```

## Common errors

### Invalid API key

Check that `APIROUTER_API_KEY` is set:

```bash
echo "$APIROUTER_API_KEY"
```

### Model not found

Copy the model name exactly. Model names are case-sensitive.

### The answer is more expensive than expected

Look at output tokens, not only input tokens. Long completions, reasoning traces, retries, and hidden application retries can change the real request cost.

## Production checklist

Before using DeepSeek in production:

1. Run 20-50 realistic prompts.
2. Record prompt tokens and completion tokens.
3. Compare accepted-answer cost, not only request cost.
4. Set output length limits where appropriate.
5. Keep a fallback model only for prompts that fail.
6. Verify pricing from the live APIRouter pricing page.

## Final code path

Use this repository if you want the runnable version:

https://github.com/apirouter-chat/apirouter-examples

Useful APIRouter links:

- Docs: https://apirouter.chat/en/docs
- Pricing: https://apirouter.chat/en/pricing
- DeepSeek API guide: https://apirouter.chat/en/deepseek-api
- Chinese AI models API: https://apirouter.chat/en/chinese-ai-models-api

The main integration pattern is simple: keep the OpenAI SDK, set `base_url` to `https://apirouter.chat/v1`, and call the DeepSeek model you want to test.
