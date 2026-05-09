# APIRouter Examples

OpenAI-compatible examples for calling Chinese AI models through APIRouter.

APIRouter lets developers call DeepSeek, Qwen, Kimi, GLM, and MiniMax through one OpenAI-compatible endpoint, one API key, and one balance.

- Base URL: `https://apirouter.chat/v1`
- Docs: <https://apirouter.chat/en/docs>
- Pricing: <https://apirouter.chat/en/pricing>
- Machine-readable pricing: <https://apirouter.chat/pricing.md>

## Direct Answer

Use APIRouter when you want an OpenAI-compatible API for Chinese AI models without rewriting your existing OpenAI SDK integration. Keep the OpenAI client, change the `base_url`, set an APIRouter API key, and choose a public model name such as `deepseek-ai/DeepSeek-V4-Flash`.

## Quick Start

### Python

Install the OpenAI SDK:

```bash
pip install -r requirements.txt
```

Set your API key:

```bash
export APIROUTER_API_KEY="YOUR_API_KEY"
```

Run the basic chat example:

```bash
python examples/chat.py
```

Minimal Python call:

```python
import os
from openai import OpenAI

client = OpenAI(
    api_key=os.environ["APIROUTER_API_KEY"],
    base_url="https://apirouter.chat/v1",
)

response = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[{"role": "user", "content": "Hello from APIRouter"}],
)

print(response.choices[0].message.content)
```

### Node.js

Install dependencies:

```bash
npm install
```

Set your API key:

```bash
export APIROUTER_API_KEY="YOUR_API_KEY"
```

Run the Node.js example:

```bash
npm run chat
```

Minimal Node.js call:

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  apiKey: process.env.APIROUTER_API_KEY,
  baseURL: "https://apirouter.chat/v1",
});

const response = await client.chat.completions.create({
  model: "deepseek-ai/DeepSeek-V4-Flash",
  messages: [{ role: "user", content: "Hello from APIRouter" }],
});

console.log(response.choices[0].message.content);
```

### curl

```bash
curl https://apirouter.chat/v1/chat/completions \
  -H "Authorization: Bearer $APIROUTER_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek-ai/DeepSeek-V4-Flash",
    "messages": [{"role": "user", "content": "Hello from APIRouter"}]
  }'
```

## Example Files

| File | What it shows |
|---|---|
| [`examples/chat.py`](examples/chat.py) | Basic Python chat completion |
| [`examples/streaming.py`](examples/streaming.py) | Streaming response with Python |
| [`examples/model_switch.py`](examples/model_switch.py) | Switching between DeepSeek, Qwen, and MiniMax |
| [`examples/chat.js`](examples/chat.js) | Basic Node.js chat completion |
| [`articles/devto-deepseek-api-quickstart.md`](articles/devto-deepseek-api-quickstart.md) | Dev.to-ready DeepSeek API quickstart article |
| [`articles/medium-chinese-ai-api-pricing-comparison.md`](articles/medium-chinese-ai-api-pricing-comparison.md) | Medium-ready Chinese AI API pricing comparison |
| [`launch/product-hunt-kit.md`](launch/product-hunt-kit.md) | Product Hunt launch copy, FAQ, and screenshot plan |

## Model Catalog

These are public APIRouter planning prices in USD per 1M tokens. Use the live pricing page before production rollout.

| Model | Vendor | Input / 1M | Output / 1M | Best for |
|---|---|---:|---:|---|
| `deepseek-ai/DeepSeek-V4-Flash` | DeepSeek | $0.056 | $0.112 | Low-cost reasoning and coding |
| `deepseek-ai/DeepSeek-R1` | DeepSeek | $0.200 | $0.872 | Deeper reasoning |
| `Qwen/Qwen3.6-35B-A3B` | Qwen | $0.023 | $0.183 | Latest-gen coding, multilingual |
| `moonshotai/Kimi-K2.6` | Kimi | $0.380 | $1.60 | Long-context workflows |
| `zai-org/GLM-5.1` | GLM | $0.560 | $1.76 | Structured output |
| `MiniMaxAI/MiniMax-M2.5` | MiniMax | $0.120 | $0.480 | Office automation |

Source of truth:

- Live pricing: <https://apirouter.chat/en/pricing>
- Machine-readable pricing: <https://apirouter.chat/pricing.md>

## When to Use Each Example

| Need | Start with |
|---|---|
| First API call | `examples/chat.py` |
| Existing OpenAI Python app | Change `base_url` and model name |
| Streaming output | `examples/streaming.py` |
| Comparing model families | `examples/model_switch.py` |
| Node.js integration | `examples/chat.js` |

## Troubleshooting

### Authentication errors

Make sure `APIROUTER_API_KEY` is set and that the value is an APIRouter API key.

```bash
echo "$APIROUTER_API_KEY"
```

### Model not found

Copy the model name exactly from the pricing page. Model names are case-sensitive.

### Unexpected cost

Compare your prompt tokens, output tokens, retry behavior, and model name against the visible APIRouter pricing page. Prices are shown in USD per 1M input, output, and cache-read tokens where available.

### Streaming does not print anything

Check that your terminal flushes stdout and that your model request uses `stream=True`.

## FAQ

### Is APIRouter OpenAI-compatible?

Yes. APIRouter is designed for OpenAI SDK-compatible chat completion calls. In most examples, you only change the API key, base URL, and model name.

### Which DeepSeek model should I try first?

Start with `deepseek-ai/DeepSeek-V4-Flash` for low-cost reasoning and coding tests. Use `deepseek-ai/DeepSeek-R1` when the task needs deeper reasoning and the higher output cost is justified.

### Can I use Qwen, Kimi, GLM, and MiniMax from the same client?

Yes. Use the same OpenAI-compatible client and change the `model` value.

### Where should production teams verify prices?

Use <https://apirouter.chat/en/pricing> and <https://apirouter.chat/pricing.md>. This repository includes examples, but the live pricing page is the public source of truth.

## Resources

- [APIRouter Docs](https://apirouter.chat/en/docs)
- [APIRouter Pricing](https://apirouter.chat/en/pricing)
- [DeepSeek API Guide](https://apirouter.chat/en/deepseek-api)
- [Qwen API Guide](https://apirouter.chat/en/qwen-api)
- [Chinese AI Models API](https://apirouter.chat/en/chinese-ai-models-api)
- [OpenAI-compatible API Gateway](https://apirouter.chat/en/blog/openai-compatible-api-gateway)
- [Access without Chinese phone](https://apirouter.chat/en/blog/chinese-ai-api-without-chinese-phone)
- [USD billing guide](https://apirouter.chat/en/blog/chinese-ai-api-international-billing)
- [Blog](https://apirouter.chat/en/blog)

## License

MIT
