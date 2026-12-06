
import os
import streamlit as st
from groq import Groq

# Easy settings to change
APP_TITLE = "My First AI Assistant"
MODEL = "openai/gpt-oss-20b"

# Page settings
st.set_page_config(
    page_title=APP_TITLE,
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 " + APP_TITLE)
st.write("Your simple AI assistant. Choose a task and enter your text.")

# Select AI task
task = st.selectbox(
    "Choose your task",
    ["Summarize", "Translate", "Write"]
)

# Text input
user_text = st.text_area(
    "Enter your text here",
    height=180,
    placeholder="Type or paste your text here..."
)

# Language selection for translation
language = "Hindi"

if task == "Translate":
    language = st.selectbox(
        "Translate into",
        ["Hindi", "English", "Marathi", "French", "Spanish", "German"]
    )

# Go button
if st.button("Go", type="primary"):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        api_key = os.getenv("GROQ_API_KEY")

        if not api_key:
            st.error(
                "Groq API key is missing. Please add GROQ_API_KEY "
                "in your Render environment settings."
            )

        else:
            if task == "Summarize":
                prompt = (
                    "Summarize the following text in simple English. "
                    "Keep the important information:\n\n" + user_text
                )

            elif task == "Translate":
                prompt = (
                    f"Translate the following text into {language}:\n\n"
                    + user_text
                )

            else:
                prompt = (
                    "Write clear, professional and well-formatted text "
                    "based on the following instructions:\n\n"
                    + user_text
                )

            try:
                client = Groq(api_key=api_key)

                with st.spinner("AI is thinking..."):
                    response = client.chat.completions.create(
                        model=MODEL,
                        messages=[
                            {
                                "role": "user",
                                "content": prompt
                            }
                        ],
                        temperature=0.7
                    )

                answer = response.choices[0].message.content

                st.subheader("AI Answer")
                st.write(answer)

            except Exception:
                st.error(
                    "Sorry, something went wrong while contacting AI. "
                    "Please try again."
                )
