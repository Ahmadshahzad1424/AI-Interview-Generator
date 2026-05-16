import uvicorn
from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from transformers import pipeline
import os
import logging
from typing import List

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("InterviewGen")

app = FastAPI(title="Internee.pk AI Interview API")

# Mount static files
os.makedirs("static", exist_ok=True)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Generative AI Core
class InterviewEngine:
    def __init__(self):
        logger.info("Initializing Generative AI (DistilGPT2)...")
        # Using a very fast, reliable model for text generation
        self.generator = pipeline("text-generation", model="distilgpt2")
        logger.info("Generative Engine Ready.")

    def generate(self, role: str, difficulty: str):
        prompt = f"Interview questions for a {difficulty} {role}:\n1."
        results = self.generator(prompt, max_new_tokens=100, num_return_sequences=1)
        
        # Clean up output
        output = results[0]['generated_text']
        # Extract the generated portion after the prompt
        generated = output.replace(prompt, "1.")
        questions = [q.strip() for q in generated.split('\n') if q.strip() and ('?' in q or '.' in q)]
        
        # Fallback if generation is too noisy
        if len(questions) < 2:
            fallback = {
                "Python Developer": ["Explain decorators and how they are used.", "What is the difference between multiprocessing and multithreading?", "How do you optimize a slow Python function?"],
                "React Intern": ["What are React Hooks and why are they used?", "Explain the difference between state and props.", "What is JSX and how does it work?"],
                "Data Scientist": ["Explain the Bias-Variance Tradeoff.", "How do you handle missing values in a dataset?", "What is the difference between Bagging and Boosting?"]
            }
            questions = fallback.get(role, ["Tell me about your most challenging project.", "How do you handle technical debt?", "Explain your debugging process."])
            
        return questions[:3]

engine = InterviewEngine()

class InterviewRequest(BaseModel):
    role: str
    difficulty: str

@app.get("/")
async def read_index():
    from fastapi.responses import FileResponse
    return FileResponse("static/index.html")

@app.post("/generate")
async def generate_interview(req: InterviewRequest):
    try:
        questions = engine.generate(req.role, req.difficulty)
        return {"questions": questions}
    except Exception as e:
        logger.error(f"Generation Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8003)
