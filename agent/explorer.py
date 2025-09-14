# agent/explorer.py
import json
from llm.client import call_llm
from agent.memory import retrieve_memory
from agent.tools import profile_search

def handle_explorer(user_input, user_id):
    try:
        retrieved_profiles = retrieve_memory(user_input, user_id) or []
        context = "\n".join(retrieved_profiles) if retrieved_profiles else "هیچ حافظه‌ای موجود نیست."
        print("🟢 Memory Retrieved:", context)

        messages = [
            {"role": "system", "content": "You are a very good explorer smart Agent..."},
            {"role": "user", "content": f"{user_input} ...and:\n\nMemory:\n{context}"}
        ]
        print("🟢 Messages Sent to LLM:", messages)

        response = call_llm(messages) or {}
        print("🟢 Raw LLM Response:", response)

        if not isinstance(response, dict):
            return "❌ پاسخ نامعتبر از مدل دریافت شد."

        if response.get("function_call"):
            try:
                args = json.loads(response["function_call"].get("arguments", "{}"))
                print("🟢 Function Call Arguments:", args)
            except Exception as e:
                print("⚠️ خطا در تبدیل آرگومان‌ها:", e)
                return "❌ خطا در پردازش آرگومان‌های تابع."

            if response["function_call"].get("name") == 'profile_create':
                return profile_search(args)

        return response.get("content", "❌ پاسخ بدون محتوا دریافت شد.")

    except Exception as Err:
        print("🔥 خطای داخلی در handle_explorer:", Err)
        print(" خطا داریم در کجا معلوم نیست : ", Err)
        #return "❌❌ یه خطای داخلی در Explorer Agent اتفاق افتاده."

def separated_prompts(user_input, user_id="default"):
    try:
        retrieved_profiles = retrieve_memory(user_input, user_id) or []
        context = "\n".join(retrieved_profiles) if retrieved_profiles else "هیچ حافظه‌ای موجود نیست."

        messages = [
            {"role": "system", "content": f"Memory:\n{context}"},
            {"role": "user", "content": user_input}
        ]

        response = call_llm(messages) or {}

        if not isinstance(response, dict) or "content" not in response:
            return "❌❌❌ ایمان، متاسفانه پاسخ از مدل دریافت نشد یا ناقص بود."

        return response["content"]

    except Exception as e:
        print("🔥 خطای داخلی در separated_prompts:", e)
        return "❌ خطای داخلی در پردازش پیام جداگانه."
