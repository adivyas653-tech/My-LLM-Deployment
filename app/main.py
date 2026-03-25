from fastapi import FastAPI
import vertexai
from vertexai.generative_models import GenerativeModel

app = FastAPI()

vertexai.init(project="project-7e2d83b6-af42-4de4-8a2", location="us-central1")

model = GenerativeModel("gemini-pro")

@app.get("/")
def home():
    return {"message": "LLM API is running"}

@app.get("/predict")
def predict(prompt: str):
    response = model.generate_content(prompt)
    return {"response": response.text}