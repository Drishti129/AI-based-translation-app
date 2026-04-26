
import os
import openai

text_to_translate = "Hello, how are you?"
api_key = os.getenv("OPENAI_API_KEY", "YOUR_KEY")
if api_key == "YOUR_KEY":
    raise ValueError("Set your API key in OPENAI_API_KEY or replace YOUR_KEY with a valid key.")

client = openai.OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

response = client.chat.completions.create(
    model="deepseek-chat",
    messages=[
        {"role": "system", "content": "You are a professional translator. Translate the text accurately."},
        {"role": "user", "content": f"Translate this to French: {text_to_translate}"}
    ]
)
print(response.choices[0].message.content)