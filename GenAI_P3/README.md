# AI Image Generator

## Description

This project is designed to generate an image from a text description using a Generative AI image-generation API.

The user enters an image description, and the application sends the prompt to the AI image-generation model.

## Technologies Used

- Python
- Google Gemini API
- Pillow
- python-dotenv

## How It Works

1. The user enters an image description.
2. The Python application sends the description to the image-generation API.
3. The AI model generates an image based on the description.
4. The generated image can be saved and displayed.

## Example

**Input:**

```text
A cute cat in the middle of a wall

## Current Status

The Task 3 application and API integration were implemented successfully.

However, image generation could not be completed because the Gemini image-generation model used in the project did not have available free-tier quota for the API key/project.

The API returned:

429 RESOURCE_EXHAUSTED