#فایل کریتور در MySRC/agent/creator.py
import json
from llm.client import call_llm
from llm.MyPrompts import system_prompt, creator_examples
from agent.tools import profile_create


def handle_creator(user_input, user_id):
    #messages = [system_prompt] + creator_examples + [{"role": "user", "content": user_input}]
    messages = [
        system_prompt,
        {"role": "user", "content": user_input}
    ]
    response = call_llm(messages)

    if not response:
        return "❌ پاسخ از LLM دریافت نشد. مطمئن شو که کلید API و تنظیمات درست باشه."

    if response.get("function_call"):
        if response["function_call"]["name"]=='profile_create':
            args = json.loads(response["function_call"]["arguments"])
            return profile_create(args)

    print("📩 Response from LLM:", response)

    #return response["content"]
    return response.get("content", "❌ خروجی معتبری از LLM دریافت نشد.")

def generate_follow_up(user_input, collected_data):
    prompt = [
        {"role": "system", "content": "بر اساس اطلاعات زیر، سوال بعدی مناسب رو بپرس."},
        {"role": "user", "content": f"اطلاعات جمع‌آوری‌شده:\n{collected_data}\n\nپاسخ کاربر:\n{user_input}"}
    ]
    response = call_llm(prompt)
    return response["content"]