# APIRouter Examples

Low-cost OpenAI-compatible API for DeepSeek, Qwen, Kimi, GLM, and MiniMax — through one endpoint.

**Base URL:** `https://apirouter.chat/v1`
**Docs:** [apirouter.chat/en/docs](https://apirouter.chat/en/docs)
**Pricing:** [apirouter.chat/en/pricing](https://apirouter.chat/en/pricing)

## Quick Start

### Python

```bash
pip install openai
```

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://apirouter.chat/v1"
)

response = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[{"role": "user", "content": "Hello"}],
)

print(response.choices[0].message.content)
```

### Node.js

```bash
npm install openai
```

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.APIROUTER_API_KEY,
  baseURL: "https://apirouter.chat/v1",
});

const response = await client.chat.completions.create({
  model: "deepseek-ai/DeepSeek-V4-Flash",
  messages: [{ role: "user", content: "Hello" }],
});

console.log(response.choices[0].message.content);
```

### curl

```bash
curl https://apirouter.chat/v1/chat/completions \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [{"role": "user", "content": "Hello"}]
  }'
```

## Streaming

```python
stream = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[{"role": "user", "content": "Explain API routing in 3 bullets."}],
    stream=True,
)

for event in stream:
    delta = event.choices[0].delta.content
    if delta:
        print(delta, end="")
```

## Available Models

| Model | Vendor | Input / 1M | Output / 1M | Best for |
|-------|--------|------------|-------------|----------|
| `deepseek-ai/DeepSeek-V4-Flash` | DeepSeek | $0.056 | $0.112 | Low-cost reasoning |
| `deepseek-ai/DeepSeek-R1` | DeepSeek | $0.200 | $0.872 | Deep reasoning |
| `Qwen/Qwen3-Coder-30B-A3B-Instruct` | Qwen | $0.028 | $0.112 | Coding |
| `Qwen/Qwen3-235B-A22B-Instruct-2507` | Qwen | $0.036 | $0.240 | Multilingual apps |
| `Pro/moonshotai/Kimi-K2.6` | Kimi | $0.380 | $1.60 | Long-context |
| `Pro/zai-org/GLM-5.1` | GLM | $0.560 | $1.76 | Structured output |
| `MiniMaxAI/MiniMax-M2.5` | MiniMax | $0.120 | $0.480 | Office automation |

See [live pricing](https://apirouter.chat/en/pricing) for current rates.

## Environment Variables

```bash
export OPENAI_API_KEY="YOUR_API_KEY"
export OPENAI_BASE_URL="https://apirouter.chat/v1"
```

## Error Handling

```python
import openai

try:
    response = client.chat.completions.create(
        model="deepseek-ai/DeepSeek-V4-Flash",
        messages=[{"role": "user", "content": "Hello"}],
    )
except openai.AuthenticationError:
    print("Invalid API key")
except openai.RateLimitError:
    print("Rate limited — retry with backoff")
except openai.APIStatusError as e:
    print(f"Error {e.status_code}: {e.message}")
```

## Examples

| File | Description |
|------|-------------|
| [`examples/chat.py`](examples/chat.py) | Basic chat completion |
| [`examples/streaming.py`](examples/streaming.py) | Streaming response |
| [`examples/model_switch.py`](examples/model_switch.py) | Switch between models |
| [`examples/chat.js`](examples/chat.js) | Node.js chat completion |

## Resources

- [Docs](https://apirouter.chat/en/docs)
- [Pricing](https://apirouter.chat/en/pricing)
- [Blog](https://apirouter.chat/en/blog)
- [DeepSeek API Guide](https://apirouter.chat/en/deepseek-api)
- [Qwen API Guide](https://apirouter.chat/en/qwen-api)

## License

MIT
