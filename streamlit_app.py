import streamlit as st
import requests as rq

st.title("🧠 it is a Smart Agent ✅ \n... made by ImanAI1991")

# حالت و شناسه کاربر
mode = st.radio("Select Mode", ["Creator", "Explorer"])
user_id = "demo_user"

# مقدار اولیه تاریخچه پیام‌ها
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ورودی کاربر
user_input = st.text_area("Your Message")

# دکمه ارسال
if st.button("Send the CMD") and user_input.strip():
    try:
        response = rq.post(
            "http://localhost:5000/chat",
            json={
                "message": user_input,
                "mode": mode,
                "user_id": user_id
            }
        )
        response.raise_for_status()  # بررسی وضعیت HTTP
        result = response.json()

        # ذخیره تاریخچه
        st.session_state.chat_history.append({
            "user": user_input,
            "bot": result.get("response", "")
        })

    except (rq.exceptions.RequestException, rq.exceptions.HTTPError) as error:
        st.error(f"❌ خطای اتصال و ارتباط سمت خدا: [{error}]")
    except ValueError:
        st.error("❌ سرور حتی یک JSON معتبر برنگرداند. لاگ‌های Flask را بررسی کنید")

# نمایش تاریخچه چت
for chat in st.session_state.chat_history:
    if mode == 'Creator':
    #st.markdown(f"me : {chat['user']}")
    #st.markdown(f"""<div style='font-style:;text-align: right; direction: rtl;color: green;'>من :</div> {chat['user']}""", unsafe_allow_html=True)
        st.markdown("""
            <style>
            @import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazir-font@v30.1.0/dist/font-face.css');
            .persian-text {
                font-family: Vazir, Tahoma, sans-serif;
                text-align: right;
                direction: rtl;
                color: green;
                font-size: 14px;
            }
            </style>
        """, unsafe_allow_html=True)
        st.markdown(f"<div class='persian-text'>تو نوشتی که : {chat['user']}</div>", unsafe_allow_html=True)

        #st.markdown(f" AI Bot : {chat['bot']}")
        st.markdown("""
                <style>
                @font-face {
                    font-family: 'BNazanin';
                    src: url('https://yourserver.com/fonts/BNazanin.woff2') format('woff2'),
                         url('https://yourserver.com/fonts/BNazanin.woff') format('woff'),
                         url('https://yourserver.com/fonts/BNazanin.ttf') format('truetype');
                }
                .nazanin-text {
                    font-family: 'BNazanin', Tahoma, sans-serif;
                    text-align: right;
                    direction: rtl;
                    color: blue;
                    font-size: 14px;
                }
                </style>""" , unsafe_allow_html=True)
        st.markdown(f"<div class='nazanin-text'>بات هوش مصنوعی گفته : {chat['bot']}</div>", unsafe_allow_html=True)
    elif mode == 'Explorer':
        st.markdown("""
                    <style>
                    @import url('https://cdn.jsdelivr.net/gh/rastikerdar/vazir-font@v30.1.0/dist/font-face.css');
                    .persian-text {
                        font-family: Vazir, Tahoma, sans-serif;
                        text-align: right;
                        direction: rtl;
                        color: red;
                        font-size: 14px;
                    }
                    </style>
                """, unsafe_allow_html=True)
        st.markdown(f"<div class='persian-text'>تو نوشتی که : {chat['user']}</div>", unsafe_allow_html=True)

        # st.markdown(f" AI Bot : {chat['bot']}")
        st.markdown("""
                        <style>
                        @font-face {
                            font-family: 'BNazanin';
                            src: url('https://yourserver.com/fonts/BNazanin.woff2') format('woff2'),
                                 url('https://yourserver.com/fonts/BNazanin.woff') format('woff'),
                                 url('https://yourserver.com/fonts/BNazanin.ttf') format('truetype');
                        }
                        .nazanin-text {
                            font-family: 'BNazanin', Tahoma, sans-serif;
                            text-align: right;
                            direction: rtl;
                            color: ;
                            font-size: 14px;
                        }
                        </style>""", unsafe_allow_html=True)
        st.markdown(f"<div class='nazanin-text'>بات هوش مصنوعی گفته : {chat['bot']}</div>", unsafe_allow_html=True)
