# Custom AI Chatbot with Memory

## Project 1 - Generative AI

### Objective

The objective of this project is to build a conversational AI chatbot
that remembers previous user messages during a live session.

### Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv

### Key Feature

The chatbot maintains an in-memory Python list called `history`.

Every user message and AI response is added to this list.

The stored conversation history is then provided to the AI model
when processing the next user message.

### How It Works

1. User enters a message.
2. The message is added to the conversation history.
3. The complete conversation history is sent to Gemini.
4. Gemini generates a response.
5. The AI response is added to the history.
6. The chatbot can use previous conversation context.

### Example

User:
My name is Bharath.

AI:
Hello Bharath!

User:
What is my name?

AI:
Your name is Bharath.

This demonstrates conversation memory.

### How to Run

Install the required packages:

```bash
pip install -r requirements.txt