import os

from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from rag import process_file, ask_question

# ==========================================
# Create Uploads Folder
# ==========================================
if not os.path.exists("uploads"):
    os.mkdir("uploads")

# ==========================================
# FastAPI App
# ==========================================
app = FastAPI()

# ==========================================
# CORS
# ==========================================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# Request Model
# ==========================================
class QuestionRequest(BaseModel):
    question: str

# ==========================================
# Home Route
# ==========================================
@app.get("/")
async def home():

    return {
        "message": "AI Doctor Backend Running"
    }

# ==========================================
# Upload Route
# ==========================================
@app.post("/upload/")
async def upload_file(file: UploadFile = File(...)):

    try:

        file_path = f"uploads/{file.filename}"

        with open(file_path, "wb") as f:

            content = await file.read()

            f.write(content)

        # Process File
        process_file(file_path)

        return {
            "success": True,
            "message": "File uploaded successfully"
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }

# ==========================================
# Ask AI
# ==========================================
@app.post("/ask/")
async def ask(data: QuestionRequest):

    try:

        answer = ask_question(data.question)

        return {
            "answer": answer
        }

    except Exception as e:

        return {
            "error": str(e)
        }

