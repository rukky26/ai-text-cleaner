
# AI Text Cleaner

## Project Description
AI Text Cleaner is a Python application that removes unnecessary formatting and strange symbols from AI-generated text while preserving the original meaning and emojis.

## Features
- Removes Markdown heading symbols.
- Removes bold and italic formatting.
- Removes strikethrough formatting.
- Removes unnecessary backticks.
- Removes invisible formatting characters.
- Removes quotation symbols and decorative divider lines.
- Reduces excessive spaces and blank lines.
- Preserves emojis.
- Includes Clean Text and Clear Text buttons.

## Technologies Used
- Python
- Streamlit
- Regular Expressions (re)

## Installation

1. Clone this repository.
2. Open the project folder in your terminal.
3. Create a virtual environment:

   `python -m venv venv`

4. Activate the environment:

   `.\venv\Scripts\Activate.ps1`

5. Install dependencies:

   `pip install -r requirements.txt`

6. Run the application:

   `streamlit run app.py`

## How It Works
Paste AI-generated text into the input box and click Clean Text. The application removes selected formatting symbols and unnecessary characters while keeping the original words and emojis.

## Limitations
The application removes selected Markdown formatting patterns. It does not detect or remove every possible unusual character.

## Future Improvements
- Support more Markdown formatting.
- Add file upload functionality.
- Improve detection of unusual characters.
