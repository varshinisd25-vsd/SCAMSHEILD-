# ScamShield 360

A beginner-friendly Flask web app that analyzes suspicious messages for scam indicators.

## Run locally

1. Install Python 3.11+.
2. Create and activate a virtual environment.
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and add your Gemini API key.
5. Run: `python app.py`
6. Open http://127.0.0.1:5000

Without a Gemini API key, the app uses a clearly labelled offline demo checker. It is a simple keyword-based fallback, not a validated fraud detector.

## Safety

This is an educational prototype, not an official fraud determination. A low score does not prove a message is safe. Never submit real OTPs, passwords, PINs or sensitive account information. Keep `.env` private and out of GitHub.
