import os
import openai
from dotenv import load_dotenv

load_dotenv()

# بارگذاری کلید API از فایل .env
openai.api_key = os.getenv("OPENAI_API_KEY")

def call_llm(messages, functions=None):
    try:
        kwargs = {
            "model": "gpt-4",
            "messages": messages
        }

        # اگر توابع تعریف شده باشن → function calling فعال شه
        if functions:
            kwargs["functions"] = functions
            kwargs["function_call"] = "auto"

        # فراخوانی مدل
        response = openai.ChatCompletion.create(**kwargs)

        if not response or not response.choices:
            return {"content": "❌ پاسخی از LLM دریافت نشد."}

        # گرفتن اولین پیام
        message = response.choices[0].message

        # امن‌سازی دسترسی
        role = getattr(message, "role", None) or message.get("role") if isinstance(message, dict) else None
        content = getattr(message, "content", None) or message.get("content") if isinstance(message, dict) else None
        function_call = getattr(message, "function_call", None) or message.get("function_call") if isinstance(message, dict) else None

        return {
            "role": role or "assistant",
            "content": content or "",
            "function_call": function_call
        }

    except Exception as e:
        print(f"❌ خطای کلی در فراخوانی مدل: {e}")
        return {"content": f"❌ خطا در تماس با LLM: {str(e)}"}
