# Mini AI Chatbot

A simple command-line chatbot built with Python and the Google Gemini API.

## Setup in VS Code (Windows)

1. Install Python 3.10 or newer.
2. Open this folder in VS Code.
3. Open Terminal and create a virtual environment:

   ```powershell
   python -m venv venv
   ```

4. Activate it:

   ```powershell
   .\\venv\\Scripts\\Activate.ps1
   ```

   If PowerShell blocks activation, run this for the current terminal only:

   ```powershell
   Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
   .\\venv\\Scripts\\Activate.ps1
   ```

5. Install dependencies:

   ```powershell
   pip install -r requirements.txt
   ```

6. Copy `.env.example` and rename the copy to `.env`.
7. Open `.env` and replace the placeholder with your Gemini API key.
   Get a key from Google AI Studio: https://aistudio.google.com/apikey
8. Run the chatbot:

   ```powershell
   python app.py
   ```

Type `exit` or `quit` to stop.

## Security

- Never share your API key.
- Do not upload `.env` to GitHub. It is already listed in `.gitignore`.
- This project uses the Gemini model ID `gemini-3.8-flash`. Model availability can depend on your API account and region.
