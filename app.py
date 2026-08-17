import streamlit as st
import google.generativeai as genai
from PIL import Image

# पेज कॉन्फ़िगरेशन
st.set_page_config(page_title="Nova AI", page_icon="🤖", layout="wide")

# साइडबार (क्रिएटर की जानकारी)
st.sidebar.title("Nova AI 🤖")
st.sidebar.markdown("### Created by Udbhav Sharma")

# लोगो/फोटो दिखाना
try:
    image = Image.open("creator.jpg")
    st.sidebar.image(image, use_container_width=True)
except Exception:
    pass

st.sidebar.markdown("---")
st.sidebar.info("Nova AI आपका पर्सनल AI असिस्टेंट है।")

# मुख्य स्क्रीन
st.title("Nova AI - Personal AI Assistant ✨")
st.write("नमस्ते! मैं Nova AI हूँ। आप मुझसे कोई भी सवाल पूछ सकते हैं।")

# API Key इनपुट
api_key = st.sidebar.text_input("अपनी Gemini API Key डालें:", type="password")

if api_key:
    genai.configure(api_key=api_key)
    
    # चैट हिस्ट्री याद रखना
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # पिछली चैट दिखाना
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # यूजर का इनपुट
    if prompt := st.chat_input("Nova AI से कुछ भी पूछें..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            try:
                model = genai.GenerativeModel("gemini-2.5-flash")
                response = model.generate_content(prompt)
                st.markdown(response.text)
                st.session_state.messages.append({"role": "assistant", "content": response.text})
            except Exception as e:
                st.error(f"एरर आया: {e}")
else:
    st.warning("👈 कृपया साइडबार में अपनी Gemini API Key दर्ज करें ताकि AI काम कर सके!")
