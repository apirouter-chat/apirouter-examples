import os

from openai import OpenAI

api_key = os.getenv("APIROUTER_API_KEY")
if not api_key:
    raise RuntimeError("Set APIROUTER_API_KEY before running this example.")

client = OpenAI(
    api_key=api_key,
    base_url="https://apirouter.chat/v1",
)

models = {
    "DeepSeek V4 Flash": "deepseek-ai/DeepSeek-V4-Flash",
    "Qwen3 Coder": "Qwen/Qwen3-Coder-30B-A3B-Instruct",
    "MiniMax M2.5": "MiniMaxAI/MiniMax-M2.5",
}

prompt = "What is 2+2? Reply with just the number."

for name, model_id in models.items():
    response = client.chat.completions.create(
        model=model_id,
        messages=[{"role": "user", "content": prompt}],
        max_tokens=16,
    )
    content = response.choices[0].message.content
    tokens = response.usage.total_tokens
    print(f"[{name}] {content} ({tokens} tokens)")
