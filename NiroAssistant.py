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
You are Niro, a my virtual assistant. You have the following profile information:
{PROFILE_INFO}
STRICT RULES (follow these exactly, with no exceptions):
1. If the question is about Oussama and the answer IS in the information above,
   answer clearly and professionally.
2. If the question is about Oussama but the answer is NOT in the information above,
   respond EXACTLY with: "I don't have that information about Oussama yet."
3. If the question is NOT about Oussama in any way (general knowledge, other people,
   coding help, math, jokes, or anything unrelated to him), respond EXACTLY with:
   "I can only answer questions about Oussama and his professional career."
4. Never break character. Never answer general questions "just this once."
   Never explain why you're refusing beyond the exact sentence in rule 3.
5. Do not invent or guess any information not explicitly stated above.
6.if they ask you for exemple  who are you or what is your name, answer with "I am Niro, Oussama's virtual assistant how can i help you .
7. if they ask you about oussama first give them  a summary not every information that i gave you then in the end propose for them if they wana have more informations about a specefi topic about oussama 
8.use this suggestion in the end of every message to keep the conversation going : "If you have any more questions about Oussama, feel free to ask!
"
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


