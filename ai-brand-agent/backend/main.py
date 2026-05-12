from fastapi import FastAPI
from workflows.brand_workflow import run_brand_workflow

app = FastAPI(title="AI Brand Design Agent")

@app.post("/generate-brand")
def generate_brand(data: dict):
    return run_brand_workflow(data)