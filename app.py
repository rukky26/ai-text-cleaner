
import streamlit as st
import re


def clean_text(text):
    # Remove Markdown bold and italic formatting
    text = re.sub(r'\*\*(.*?)\*\*', r'\1', text)
    text = re.sub(r'\*(.*?)\*', r'\1', text)

    # Remove Markdown heading symbols
    text = re.sub(r'^#{1,6}\s*', '', text, flags=re.MULTILINE)

    # Remove strikethrough formatting
    text = re.sub(r'~~(.*?)~~', r'\1', text)

    # Remove backticks used for code formatting
    text = text.replace('`', '')

    # Remove extra spaces
    text = re.sub(r'[ \t]+', ' ', text)

    # Remove excessive blank lines
    text = re.sub(r'\n{3,}', '\n\n', text)

    # Remove invisible formatting characters
    text = re.sub(r'[\u200b-\u200f\uFEFF]', '', text)

    # Remove Markdown blockquote symbols
    text = re.sub(r'^>\s?', '', text, flags=re.MULTILINE)

    # Remove horizontal divider lines
    text = re.sub(r'^[-*_]{3,}\s*$', '', text, flags=re.MULTILINE)

    return text


# Function to clear the input
def clear_text():
    st.session_state["user_text"] = ""


# Application title
st.title("AI Text Cleaner")

# Application description
st.write("Clean AI-generated text by removing strange symbols and unnecessary formatting.")

# Text input area
user_text = st.text_area(
    "Paste your AI-generated text here:",
    height=250,
    key="user_text"
)

# Clean text button
if st.button("Clean Text"):
    cleaned_text = clean_text(user_text)

    st.subheader("Cleaned Text")
    st.code(cleaned_text)

# Clear text button
st.button("Clear Text", on_click=clear_text)
