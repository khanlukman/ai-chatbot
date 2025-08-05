import streamlit as st
import google.generativeai as genai

# Set Gemini API key
genai.configure(api_key="AIzaSyC82vQ9EDnpkp0XIGhBcCvARAkXqUpS8b0")  # Paste your Gemini API key here
model = genai.GenerativeModel("gemini-1.5-flash")

# Streamlit page setup
st.set_page_config(page_title="AI Chatbot", layout="centered")

# Chat CSS styling
st.markdown("""
    <style>
        .user-msg, .bot-msg {
            padding: 10px 15px;
            border-radius: 25px;
            max-width: 80%;
            margin: 8px 0;
            font-weight: bold;
            word-wrap: break-word;
        }
        .user-msg {
            background-color: #5F4B8B;
            color: white;
            margin-left: auto;
        }
        .bot-msg {
            background-color: #E8E8FF;
            color: #333;
            margin-right: auto;
        }
        .message-block {
            display: flex;
            flex-direction: column;
        }
    </style>
""", unsafe_allow_html=True)

st.title("🤖  AI Chatbot")

# Chat history initialization
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# Display chat messages
with st.container():
    st.markdown('<div class="message-block">', unsafe_allow_html=True)
    for sender, message in st.session_state.chat_history:
        css_class = "user-msg" if sender == "You" else "bot-msg"
        st.markdown(f'<div class="{css_class}">{message}</div>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

# Chat input
with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Your message", key="input_text")
    send = st.form_submit_button("Send")

    if send and user_input.strip():
        # Append user input
        st.session_state.chat_history.append(("You", user_input))

        # Show a loading spinner while waiting for response
        with st.spinner("AI is typing..."):
            try:
                response = model.generate_content(user_input)
                bot_reply = response.text.strip()
            except Exception as e:
                bot_reply = "❌ Sorry, something went wrong: " + str(e)

        # Append bot response
        st.session_state.chat_history.append(("AI", bot_reply))
