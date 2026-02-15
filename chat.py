import os
from dotenv import load_dotenv
from openai import OpenAI
import gradio as gr


MODEL_ENDPOINTS = {
    "gpt-3.5-turbo": {"type": "openai", "base_url": "https://api.openai.com/v1", "api_key": ""},
    "gpt-4.1-mini": {"type": "openai", "base_url": "https://api.openai.com/v1", "api_key": ""}
}

tool_list_brotherhood = {
    "name": "list_brotherhoods",
    "description": "List all brotherhoods that the candidate may choose to join.",
    "parameters": {
        "type": "object",
        "properties": {},
        "required": [],
        "additionalProperties": False
        }
}


def load_api():
    load_dotenv(override=True)
    openai_key = os.getenv('OPENAI_API_KEY')
    if not openai_key:
        raise RuntimeError("Error: Nenhuma OpenAI API key foi encontrada!")
    elif not openai_key.startswith("sk-proj-"):
        raise RuntimeError("Error: An OpenAI API key was found, but it doesn't start sk-proj-; please check you're using the right key")
    elif openai_key.strip() != openai_key:
        raise RuntimeError("Error: An OpenAI API key was found, but it looks like it might have space or tab characters at the start or end - please remove them!")

    for model in MODEL_ENDPOINTS.values():
        model['api_key'] = openai_key



def voiceover(message):
    openai = OpenAI()
    response = openai.audio.speech.create(
        model="gpt-4o-mini-tts",
        voice="onyx",    # Also, try replacing onyx with alloy or coral
        input=message
        )
    return response.read()


if __name__ == "__main__":
    load_api()
    client = OpenAI()
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": "What is the capital of France?"}
        ]
        # tools=[tool_list_brotherhood]
  )
    print(response.choices[0].message.content)

