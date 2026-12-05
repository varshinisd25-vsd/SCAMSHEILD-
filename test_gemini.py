
from dotenv import load_dotenv
import os
from google import genai
from google.genai import errors

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

if not api_key:
    print("ERROR: API key not found")
else:
    try:
        print("Connecting to Gemini...")
        print("Model:", model)

        client = genai.Client(api_key=api_key)

        response = client.models.generate_content(
            model=model,
            contents="Reply with exactly: GEMINI CONNECTION SUCCESSFUL"
        )

        print("\nSUCCESS!")
        print(response.text)

    except errors.APIError as e:
        print("\nGEMINI API ERROR")
        print("Error code:", e.code)
        print("Details:", e.message)

    except Exception as e:
        print("\nOTHER ERROR")
        print(type(e).__name__, str(e))
