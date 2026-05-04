from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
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
print(f"\nTokens: {response.usage.prompt_tokens} prompt + {response.usage.completion_tokens} completion")
