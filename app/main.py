from fastapi import FastAPI
from app.faq_data import faq

app = FastAPI()

@app.get("/")
def home():
    return {"message": "AI FAQ Assistant Running"}

@app.get("/ask")
def ask(question: str):
    answer = faq.get(question.lower(), "Sorry, I don't know the answer.")
    return {"question": question, "answer": answer}