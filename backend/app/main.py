from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware

from app.agents.meeting_pipeline import process_meeting

app = FastAPI(title="AI Meeting Assistant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/process")
def process_upload(file: UploadFile = File(...)):
    content = file.file.read().decode("utf-8", errors="ignore")
    result = process_meeting(file.filename, content)
    return result
