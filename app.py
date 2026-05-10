import streamlit as st
import google.generativeai as genai

# إعداد واجهة الموقع
st.set_page_config(page_title="روبوت الذكاء الاصطناعي الخاص بي", layout="centered")
st.title("🤖 MEDX1")
st.write("مرحباً بك! أنا مساعدك الشخصي المدعوم بذكاء Gemini.")

# جلب مفتاح API من إعدادات الاستضافة (سندخله لاحقاً)
if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
else:
    st.error("من فضلك قم بضبط مفتاح GOOGLE_API_KEY في الإعدادات.")

model = genai.GenerativeModel('import google.generativeai as genai')

# إنشاء ذاكرة للمحادثة
if "messages" not in st.session_state:
    st.session_state.messages = []

# عرض الرسائل السابقة
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# منطقة إدخال المستخدم
if prompt := st.chat_input("تفضل اسالني..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # توليد الرد من الذكاء الاصطناعي
    with st.chat_message("assistant"):
        try:
            response = model.start_chat().send_message(prompt)
            st.markdown(response.text)
            st.session_state.messages.append({"role": "assistant", "content": response.text})
        except Exception as e:
            st.error(f"حدث خطأ: {e}")
