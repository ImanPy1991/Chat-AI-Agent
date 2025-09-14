import traceback
from agent.explorer import handle_explorer
from agent.creator import handle_creator
from agent.memory import summarize_session
from db.relational import save_session

def handle_chat(user_input, mode, user_id="default"):
    """
    Router اصلی برای انتخاب Agent مناسب
    """
    try:
        print(f"\n🚀 Router Called for -> | mode={mode} | user_id={user_id}")
        print(f"📝 User Input is: {user_input}")

        if mode.lower() == "explorer":
            print(f'in ba horoofe kuchik miad birun: [{mode.lower()}]')
            response = handle_explorer(user_input, user_id)
        elif mode.lower() == "creator":
            response = handle_creator(user_input, user_id)
        else:
            response = f"❌ حالت ناشناخته: {mode} (باید 'Explorer' یا 'Creator' باشد)"

        print(f"✅ Iman mate, now Agent Response is : {response}\n")
        return response

    except Exception as e:
        print("🔥 خطای داخلی در router.py")
        print("📌 Exception is :", str(e))
        print("📌 Traceback is :", traceback.format_exc())
        return f"❌ خطای داخلی در Router: {str(e)}"

def end_session(messages, session_id, user_id):
    summary = summarize_session(messages, session_id)
    save_session(session_id, user_id, "\n".join(messages), summary)