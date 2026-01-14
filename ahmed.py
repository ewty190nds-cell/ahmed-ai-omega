import streamlit as st
import google.generativeai as genai
import time
import random
import datetime

# ==============================================================================
# 1. إعدادات النظام (SYSTEM CONFIG)
# ==============================================================================
st.set_page_config(
    page_title="Ahmed Al-Balushi | AI Commander",
    page_icon="🦅",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️⬇️
# ضع مفتاحك هنا ليعمل الذكاء الحقيقي
API_KEY = "AIzaSyDIQHWG4uscaBBHhGr6NIhDVWcxXe_u3Ow"
# ⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️⬆️

# ==============================================================================
# 2. المحرك الذكي (BRAIN ENGINE - AUTO DISCOVERY)
# ==============================================================================
def get_ai_response(prompt):
    """محاولة الاتصال بالعقل الحقيقي، وإذا فشل نستخدم المحاكي"""
    try:
        genai.configure(api_key=API_KEY)
        
        # البحث عن أي موديل شغال في حسابك
        active_model = None
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                active_model = genai.GenerativeModel(m.name)
                break
        
        if active_model:
            response = active_model.generate_content(prompt)
            return response.text
        else:
            return "SIMULATION_MODE"
            
    except Exception:
        return "SIMULATION_MODE"

# ==============================================================================
# 3. تصميم الجرافيكس (MATRIX VISUALS)
# ==============================================================================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Cairo:wght@400;900&family=Share+Tech+Mono&display=swap');

    .stApp {
        background-color: #000;
        background-image: 
            linear-gradient(rgba(0, 10, 0, 0.9), rgba(0, 0, 0, 0.9)),
            repeating-linear-gradient(0deg, transparent, transparent 1px, #0f0 1px, transparent 2px);
        background-size: cover, 100% 100%;
        color: #0f0;
        font-family: 'Share Tech Mono', monospace;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    .mega-title {
        font-family: 'Cairo', sans-serif;
        font-size: 6rem;
        font-weight: 900;
        text-align: center;
        background: linear-gradient(to bottom, #fff, #0f0, #003300);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-shadow: 0 0 10px #0f0;
        animation: pulse 2s infinite;
    }

    .stTextInput > div > div > input {
        background-color: #000;
        color: #0f0;
        border: 2px solid #0f0;
        font-family: 'Cairo', sans-serif;
    }

    .stChatMessage {
        background-color: rgba(0, 20, 0, 0.9) !important;
        border: 1px solid #0f0 !important;
        color: #0f0 !important;
        font-family: 'Cairo', sans-serif;
        font-size: 18px;
    }

    div.stButton > button {
        background: #000;
        color: #0f0;
        border: 2px solid #0f0;
        padding: 15px 40px;
        font-size: 20px;
        width: 100%;
        transition: 0.3s;
    }
    div.stButton > button:hover {
        background: #0f0;
        color: #000;
        box-shadow: 0 0 30px #0f0;
    }

    @keyframes pulse {
        0% { text-shadow: 0 0 10px #0f0; }
        50% { text-shadow: 0 0 30px #0f0; }
        100% { text-shadow: 0 0 10px #0f0; }
    }
</style>
""", unsafe_allow_html=True)

# ==============================================================================
# 4. واجهة النظام (INTERFACE)
# ==============================================================================

if 'page' not in st.session_state:
    st.session_state.page = 'HOME'
if 'messages' not in st.session_state:
    st.session_state.messages = []

# --- الصفحة الرئيسية ---
if st.session_state.page == 'HOME':
    st.write("##")
    st.markdown('<div class="mega-title">أحمد البلوشي</div>', unsafe_allow_html=True)
    st.markdown('<h3 style="text-align:center; color:white; letter-spacing:5px;">ADVANCED AI SYSTEM</h3>', unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        st.write("##")
        if st.button("تشغيل النظام | INITIALIZE"):
            # شاشة تحميل وهمية
            my_bar = st.progress(0)
            status = st.empty()
            for i in range(100):
                time.sleep(0.01)
                my_bar.progress(i + 1)
                if i % 20 == 0:
                    status.code(f"LOADING MODULES... {i}%")
            st.session_state.page = 'CHAT'
            st.rerun()

# --- صفحة الشات ---
elif st.session_state.page == 'CHAT':
    
    # القائمة الجانبية
    with st.sidebar:
        st.header("بيانات النظام")
        st.code(f"USER: AHMED AL-BALUSHI\nSTATUS: ONLINE\nKEY: ENCRYPTED")
        if st.button("خروج"):
            st.session_state.page = 'HOME'
            st.rerun()

    st.markdown('<h2 style="color:#0f0; border-bottom:1px solid #0f0;">غرفة القيادة</h2>', unsafe_allow_html=True)

    # عرض الرسائل
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="🦅" if msg["role"] == "assistant" else "👤"):
            st.markdown(msg["content"])

    # الإدخال
    if prompt := st.chat_input("اكتب سؤالك هنا يا أحمد..."):
        # عرض سؤال المستخدم
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        # معالجة الرد
        with st.chat_message("assistant", avatar="🦅"):
            res_box = st.empty()
            
            # محاولة جلب رد حقيقي
            with st.spinner("جاري الاتصال بالأقمار الصناعية..."):
                ai_reply = get_ai_response(prompt)
            
            # إذا فشل المفتاح، نستخدم الردود الجاهزة
            if ai_reply == "SIMULATION_MODE":
                sim_responses = [
                    "أوامرك مطاعة يا أحمد، لكن يبدو أن هناك مشكلة في مفتاح الاتصال.",
                    "النظام يعمل، لكن لا يمكنني تحليل هذا السؤال بدون مفتاح API صحيح.",
                    "ممتاز يا أحمد! (ملاحظة: ضع المفتاح في الكود لأجيبك إجابة حقيقية)."
                ]
                final_reply = random.choice(sim_responses)
            else:
                final_reply = ai_reply

            # تأثير الكتابة
            full_text = ""
            for char in final_reply: # يكتب حرف حرف
                full_text += char
                res_box.markdown(full_text + "█")
                time.sleep(0.01) # سرعة الكتابة
            res_box.markdown(full_text)
            
            st.session_state.messages.append({"role": "assistant", "content": final_reply})