from fastapi import FastAPI
from pydantic import BaseModel
from langchain_ollama.chat_models import ChatOllama
from langchain_core.messages import AIMessage


app = FastAPI(title="TinyLlama Chat API For Recipes")
llm = ChatOllama(model= "llama-3.2-3b-finetuned-for-recipes")


class ChatRequest(BaseModel):
    prompt: str

class ChatResponse(BaseModel):
    response: str


@app.post("/api/chat/completion", response_model=ChatResponse)
async def chat(request: ChatRequest):
    user_query = request.prompt
    ai_response : AIMessage = llm.invoke(user_query)   
    return ChatResponse(response=ai_response.content)
