import openai
from pdf_loader import load_pdf
from youtube_loader import get_transcript

openai.api_key = "sk-xxxxxxxxxxxx"

pdf_text = "Add your economics.pdf here"
yt_text = get_transcript("Ec19ljjvlCI")

context = pdf_text + yt_text

def ask_ai(question):
    prompt = f"You are a teacher. Answer based on context.\nQuestion: {question}\nContext:{context}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content

def generate_summary():
    prompt = f"Summarize key concepts and exam tips:\n{context}"
    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[{"role":"user","content":prompt}]
    )
    return response.choices[0].message.content
