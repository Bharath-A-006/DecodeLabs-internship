from dotenv import load_dotenv
from google import genai
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

# Check API key
if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
    exit()

# Create Gemini client
client = genai.Client(api_key=api_key)

# Chat memory
history = []

print("=" * 50)
print("       CUSTOM AI CHATBOT WITH MEMORY")
print("=" * 50)
print("Type 'exit' to stop.")
print()

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("AI: Goodbye!")
        break

    # Show conversation history
    if user_input.lower() == "/history":
        print("\n--- Conversation History ---")

        for message in history:
            print(f"{message['role']}: {message['content']}")

        print("-----------------------------\n")
        continue

    # Add user message to memory
    history.append({
        "role": "user",
        "content": user_input
    })

    # Convert history into a prompt
    conversation = ""

    for message in history:
        conversation += (
            message["role"] + ": " +
            message["content"] + "\n"
        )

    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=conversation
        )

        ai_response = response.text

        # Add AI response to memory
        history.append({
            "role": "assistant",
            "content": ai_response
        })

        print("AI:", ai_response)
        print()

    except Exception as e:
        print("Error:", e)