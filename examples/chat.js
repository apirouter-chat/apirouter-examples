import OpenAI from "openai";

if (!process.env.APIROUTER_API_KEY) {
  throw new Error("Set APIROUTER_API_KEY before running this example.");
}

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
console.log(
  `\nTokens: ${response.usage.prompt_tokens} prompt + ${response.usage.completion_tokens} completion`
);
