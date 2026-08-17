from dotenv import load_dotenv
from google import genai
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
print("     AUTOMATED COPYWRITING & TONE TRANSFORMER")
print("=" * 50)

# Get user inputs
product_name = input("Enter Product Name: ")
description = input("Enter Product Description: ")
platform = input("Enter Platform (Instagram/LinkedIn/Email): ")
tone = input("Enter Tone (Professional/Friendly/Exciting): ")

# Dynamic prompt template
prompt = f"""
You are a professional marketing copywriter.

Create marketing content for the following product:

Product Name: {product_name}
Product Description: {description}
Platform: {platform}
Tone: {tone}

Write the content specifically for the selected platform.
Use the requested tone.
Make the content clear, attractive, and professional.
"""

try:
    response = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
        config={
            "temperature": 0.9,
            "top_p": 0.8
        }
    )

    print("\n--- Generated Marketing Content ---")
    print(response.text)

except Exception as e:
    print("Error:", e)