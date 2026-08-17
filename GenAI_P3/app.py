from dotenv import load_dotenv
from google import genai
from google.genai import types
import os

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
    exit()

# Create Gemini client
client = genai.Client(api_key=api_key)

print("=" * 50)
print("       MULTIMODAL IMAGE GENERATION STUDIO")
print("=" * 50)

prompt = input("Enter your image description: ")

try:
    response = client.models.generate_content(
        model="gemini-2.5-flash-image",
        contents=prompt,
        config=types.GenerateContentConfig(
            response_modalities=["TEXT", "IMAGE"]
        )
    )

    for part in response.candidates[0].content.parts:
        if part.text is not None:
            print("\nAI:", part.text)

        elif part.inline_data is not None:
            image = part.as_image()
            image.save("generated_image.png")
            print("\nImage generated successfully!")
            print("Saved as: generated_image.png")

except Exception as e:
    print("\nError:", e)