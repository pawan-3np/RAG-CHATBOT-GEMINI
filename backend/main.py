from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from rag_pipeline import generate_answer

app = FastAPI(title="ChatBot llm", description="A simple llm designed for the to Ans the queries")

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)

@app.get("/")
def root():
    return {"message":"RAG Chatbot Backend Running"}

@app.post("/chat/")
async def chat(request: Request):
    data = await request.json()
    query = data.get("query")
    tag = data.get("tag")
    answer = generate_answer(query, tag)
    return {"response": answer}