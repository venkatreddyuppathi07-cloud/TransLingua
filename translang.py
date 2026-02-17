from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure API key
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

# Generation settings (Portal style)
generation_config = {
    "temperature": 0.3,
    "top_p": 0.95,
    "top_k": 40,
    "max_output_tokens": 2048,
    "response_mime_type": "text/plain",
}

# Initialize model (Working available model)
model = genai.GenerativeModel(
    model_name="models/gemini-2.5-flash",
    generation_config=generation_config,
)

# Function to translate text
def translate_text(text, source_language, target_language):

    prompt = f"""
    Translate the following text from {source_language} to {target_language}.
    Only return the translated text.

    Text:
    {text}
    """

    response = model.generate_content(prompt)
    return response.text


# Streamlit UI
def main():

    st.set_page_config(page_title="AI-Powered Language Translator", page_icon="🌍")
    st.header("🌍 AI-Powered Language Translator")

    text = st.text_area("📝 Enter text to translate:")

    languages = ["English", "Spanish", "French", "German", "Chinese"]

    source_language = st.selectbox("🌐 Select source language:", languages)
    target_language = st.selectbox("🌎 Select target language:", languages)

    if st.button("🔁 Translate"):

        if text.strip():

            try:
                translated_text = translate_text(text, source_language, target_language)

                st.subheader("🗣 Translated Text:")
                st.write(translated_text)

            except Exception as e:
                st.error(f"⚠️ Error: {str(e)}")

        else:
            st.warning("⚠️ Please enter text to translate.")


if __name__ == "__main__":
    main()