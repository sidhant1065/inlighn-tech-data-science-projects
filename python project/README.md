# Voice-Activated AI Chatbot
A simple Python command-based assistant for the INLIGHN TECH internship.

## Setup
1. Open the folder in VS Code or PowerShell.
2. Create a virtual environment: `python -m venv .venv`
3. Activate it on Windows: `.venv\Scripts\activate`
4. Install packages: `pip install -r requirements.txt`
5. Run: `python voice_chatbot.py`
6. Choose y for voice mode, or n for the keyboard fallback.

Commands: hello, time, date, open Google, open YouTube, search Wikipedia Python, search machine learning, write note revise SQL, read notes, help, exit.

Voice recognition and Wikipedia require an internet connection; microphone permissions and PyAudio are required for voice mode. Shutdown/restart commands are omitted to prevent accidental data loss. The assistant uses rule-based commands rather than a generative AI model.
