from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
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
