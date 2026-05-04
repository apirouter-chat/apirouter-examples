import os

from openai import OpenAI

api_key = os.getenv("APIROUTER_API_KEY")
if not api_key:
    raise RuntimeError("Set APIROUTER_API_KEY before running this example.")

client = OpenAI(
    api_key=api_key,
    base_url="https://apirouter.chat/v1",
)

stream = client.chat.completions.create(
    model="deepseek-ai/DeepSeek-V4-Flash",
    messages=[{"role": "user", "content": "Explain API routing in 3 bullets."}],
    stream=True,
)

for event in stream:
    delta = event.choices[0].delta.content
    if delta:
        print(delta, end="", flush=True)

print()
