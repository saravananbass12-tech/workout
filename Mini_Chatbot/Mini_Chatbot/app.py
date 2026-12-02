import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Add your Gemini API key to the .env file."
    )

client = genai.Client(api_key=api_key)
chat = client.chats.create(
    model="gemini-3.6-flash"
)

print("=" * 50)
print("              MINI AI CHATBOT")
print("=" * 50)
print("Hello! Ask me anything.")
print("Type 'exit' to quit.")
print("-" * 50)

try:
    while True:
        user_message = input("\nYou: ").strip()

        if user_message.lower() in {"exit", "quit"}:
            print("\nBot: Goodbye! Have a great day.")
            break

        if not user_message:
            print("Bot: Please enter a message.")
            continue

        try:
            response = chat.send_message(user_message)
            print("\nBot:", response.text or "I couldn't generate a text response.")
        except Exception as error:
            print(f"\nBot: Sorry, an API error occurred: {error}")
finally:
    client.close()
