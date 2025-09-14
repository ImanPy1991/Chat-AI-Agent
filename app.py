from flask import Flask, request, jsonify, render_template
from agent.router import handle_chat
from config import load_configuration

app = Flask(__name__)

@app.route('/')
def home():
    return """
    <!DOCTYPE html>
    <html lang="fa">
    <head>
        <meta charset="UTF-8">
        <title>صفحه اول</title>
    </head>
    <body>
        <h1>سلام ایمان! بکند اجرا شده است 🚀</h1>
        <p>برای اجرای streamlit_app:</p>
        <p><code>streamlit run streamlit_app.py</code></p>
        <p>برای اجرای app.py:</p>
        <p><code>python app.py</code></p>
    </body>
    </html>
    """

@app.route("/chat", methods=["GET", "POST"])
def chat():

    if request.method == 'GET':
        return jsonify({"message": "برای استفاده از این مسیر، باید درخواست POST رو با JSON ارسال کنی"})

    try:
        data = request.get_json(silent=True)
        print(f'iman it is \03[95m Data \033[0m : .... {data}')

        if not data:
            return jsonify({"response": "❌ داده‌ای دریافت نشد. مطمئن شو که Content-Type برابر application/json باشه."}), 400


        user_input = data.get("message")
        mode = data.get("mode")  # Creator یا Explorer
        user_id = data.get("user_id") #, "default"


        if not user_input or not mode:
            return jsonify({"response": "❌ فیلدهای 'message' و 'mode' الزامی هستند"}), 400

        print("📩 ایمان جان، داده دریافت شد:", data)

        response = handle_chat(user_input, mode, user_id)
        if not response:
            print("❌ پاسخ نامعتبر دریافت شد.")
            return jsonify({"response": "❌ پاسخ نامعتبر دریافت شد."}), 500

        return jsonify({"response": str(response)})

    except Exception as ImanError:
        print("🔥 ایمان جان، خطای داخلی داری:", ImanError)
        return jsonify({"response":  f" ❌ خطای داخلی سرور : {str(ImanError)}"}) , 500

if __name__ == "__main__":
    app.run(debug=True , port=5000)
