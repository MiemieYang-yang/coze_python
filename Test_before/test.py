# import openai
from openai import OpenAI
import os

API_KEY = os.getenv("ALI_API_KEY")
client = OpenAI(api_key=API_KEY, base_url="https://dashscope.aliyuncs.com/compatible-mode/v1")

messages = [
    {"role": "system", "content": "You are a helpful assistant"},
    {"role": "user", "content": "介绍下你自己"}]

completion = client.chat.completions.create(
    model="qwen-plus",
    messages=messages
)

print(completion.model_dump_json())
print(completion.choices[0].message.content)
