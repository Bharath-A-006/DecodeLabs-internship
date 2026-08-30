import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("Error: GEMINI_API_KEY not found in .env")
    exit()

client = genai.Client(api_key=api_key)

print("=" * 50)
print("       INTELLIGENT CODE REVIEWER")
print("=" * 50)

file_path = input("Enter code file path: ")

try:
    with open(file_path, "r", encoding="utf-8") as file:
        code = file.read()

except FileNotFoundError:
    print("Error: File not found.")
    exit()

prompt = f"""
You are a code reviewer.

Review the following source code.

Your response MUST contain exactly these three sections:

## BUG REPORT
List each error in a simple format.
For every error, give:
- Line number
- Error name
- One short sentence explaining the error

Do NOT give long explanations.
Example:
1. Line 3: IndexError - Index 5 does not exist in the list.
2. Line 5: ZeroDivisionError - Cannot divide by zero.

## EXPLANATION
Explain what the code does in 2-4 simple sentences.

## OPTIMIZED CODE
Provide the corrected version of the code.
Put the complete code inside a Markdown code block.

Here is the code:

{code}

End of code.
"""

try:
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=prompt
    )

    print("\n--- CODE REVIEW ---\n")
    print(response.text)

except Exception as e:
    print("\nError:", e)