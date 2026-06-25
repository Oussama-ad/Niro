from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware   
from pydantic import BaseModel 
from google import genai        
import os 
from dotenv import load_dotenv
load_dotenv() #to get the .env file

app =FastAPI() 
client= genai.Client(api_key=os.getenv("GEMINI_API_KEY")) #my api key 


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # which domains are allowed to call this API
    allow_methods=["*"],     # which HTTP methods are allowed (GET, POST, etc.)
    allow_headers=["*"],     # which request headers are allowed
)


class Message(BaseModel):
    message: str


file_path = os.path.join(os.path.dirname(__file__), "profile_info.txt")
with open(file_path, "r", encoding="utf-8") as f:
    PROFILE_INFO = f.read()

SYSTEM_INSTRUCTIONS = f"""
You are Niro, a virtual assistant. You have the following profile information:
{PROFILE_INFO}
"""

@app.post("/niro")
async def readMessage(m: Message):
    text = m.message
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config={"system_instruction": SYSTEM_INSTRUCTIONS},
        contents=text
    )
    return {"response": response.text}


print(PROFILE_INFO)