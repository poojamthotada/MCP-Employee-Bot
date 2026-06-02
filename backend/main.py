import os
import shutil

from fastapi import (
    FastAPI,
    UploadFile,
    File
)

from fastapi.middleware.cors import CORSMiddleware

from pydantic import BaseModel

from agents.coordinator import extract_intent

from agents.validator import validate_and_execute

from utils.file_parser import parse_file


# FASTAPI APP
app = FastAPI()


# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# REQUEST MODEL
class ChatRequest(BaseModel):
    question: str


# ROOT
@app.get("/")
def home():

    return {
        "message": "MCP Employee Bot Running ✅"
    }

                                       
# CHAT API
@app.post("/chat")
async def chat(req: ChatRequest):

    try:

        # EXTRACT INTENT
        data = extract_intent(
            req.question
        )

        print("AI OUTPUT:")
        print(data)

        # EXECUTE
        result = validate_and_execute(
            data
        )

        return {
            "response": result
        }

    except Exception as e:

        return {
            "response":
            f"❌ Error: {str(e)}"
        }


# FILE UPLOAD API
@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...)
):

    try:

        # CREATE uploads folder
        os.makedirs(
            "uploads",
            exist_ok=True
        )

        file_path = (
            f"uploads/{file.filename}"
        )

        # SAVE FILE
        with open(
            file_path,
            "wb"
        ) as buffer:

            shutil.copyfileobj(
                file.file,
                buffer
            )

        # PARSE FILE
        text = parse_file(file_path)

        print("EXTRACTED TEXT:")
        print(text)

        if not text.strip():

            return {
                "response":
                "❌ No readable content found"
            }

        # AI INTENT
        data = extract_intent(text)

        print("AI OUTPUT:")
        print(data)

        # EXECUTE
        result = validate_and_execute(
            data
        )

        return {
            "response": result
        }

    except Exception as e:

        print("UPLOAD ERROR:")
        print(str(e))

        return {
            "response":
            f"❌ Upload failed: {str(e)}"
        }