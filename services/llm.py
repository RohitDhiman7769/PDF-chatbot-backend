import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY", "AIzaSyAbEOdJHY2rBAVlRwHDhNRMSJbLQ7VSZuc"))

model = genai.GenerativeModel("gemini-1.5-flash")

def generate_answer(question, context):

    prompt = f"""
    Answer the question based only on the context below.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = model.generate_content(prompt)

    return response.text
