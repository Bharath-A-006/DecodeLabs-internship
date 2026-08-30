# Task 4 - Intelligent Code Reviewer & Explainer

## Description

This project uses Generative AI to review source code.

The user provides a Python, JavaScript, or Java code file. The application reads the code and sends it to the Gemini API for analysis.

The AI provides:
- Bug Report
- Code Explanation
- Optimized Code

## Technologies Used

- Python
- Google Gemini API
- python-dotenv

## How It Works

1. User enters the path of a code file.
2. The application reads the code.
3. The code is sent to Gemini as context.
4. Gemini analyzes the code.
5. The application displays the bug report, explanation, and optimized code.

## Example

Input file:

```text
sample.py