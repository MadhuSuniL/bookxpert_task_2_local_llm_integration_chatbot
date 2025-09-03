import chainlit as cl
import requests

COMPLETION_API_URL = "http://localhost:8000/api/chat/completion"

@cl.set_starters
async def set_starters():
    return [
        cl.Starter(
            label="I only have coconut, sugar, and flour. What can I make?",
            message="I only have coconut, sugar, and flour. What can I make?",
        ),
        cl.Starter(
            label="I only have sour cream, noodles, and cheese. What can I make?",
            message="I only have sour cream, noodles, and cheese. What can I make?",
        ),
        cl.Starter(
            label="I only have chicken, rice, beans, and salsa. What can I make?",
            message="I only have chicken, rice, beans, and salsa. What can I make?",
        )
    ]
    

@cl.step(name="Llama 3.2 3B Finetuned Model", type="llm")
async def api_call(prompt : str):
    answer = ""
    try:
        payload = {"prompt": prompt}
        response = requests.post(COMPLETION_API_URL, json=payload)
        response.raise_for_status()
        data = response.json()
        answer = data.get("response", "Sorry, I didn't get a response from the API.")

    except requests.exceptions.RequestException as e:
        answer = "Sorry, Something went wrong!"

    return answer

@cl.on_message
async def on_message(msg: cl.Message):
    answer = await api_call(msg.content)
    response = cl.Message(content="")

    for token in answer:
        await response.stream_token(token)
    await response.send()