import os
import sys

from openai import OpenAI


def load_env(path=".env", set_environ=True):
    if not os.path.exists(path):
        return {}

    env = {}
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                continue
            key, value = line.split("=", 1)
            key = key.strip()
            value = value.strip()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in ('"', "'"):
                value = value[1:-1]
            env[key] = value
            if set_environ:
                os.environ.setdefault(key, value)

    return env


load_env()

api_key = os.getenv("DEEPSEEK_API_KEY")
if not api_key:
    print("错误：未找到 DEEPSEEK_API_KEY 环境变量")
    sys.exit(1)

client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")

messages = []

while True:
    try:
        user_input = input("你: ").strip()
    except (EOFError, KeyboardInterrupt):
        print()
        break

    if user_input.lower() in ("exit", "quit", "q"):
        break

    if not user_input:
        continue

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=messages,
            stream=True,
        )
    except Exception as e:
        print(f"请求出错: {e}")
        continue

    print("AI: ", end="", flush=True)
    reply = ""
    for chunk in response:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
            reply += delta
    print()

    messages.append({"role": "assistant", "content": reply})
