import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

print("DEBUG (llm_utils): GOOGLE_API_KEY =", os.getenv("GOOGLE_API_KEY"))
print("DEBUG (llm_utils): GEMINI_API_KEY =", os.getenv("GEMINI_API_KEY"))

api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")

if not api_key:
    raise Exception("❌ Gemini API key missing!")




genai.configure(api_key=api_key)
model = genai.GenerativeModel("models/gemini-2.5-flash")





def expand_keywords(text, n=5):
    prompt = f"Generate {n} relevant keywords for: {text}. Only return the keywords."
    result = model.generate_content(prompt)
    kw = result.text.strip().split("\n")
    return [k.strip() for k in kw if k.strip()][:n]

def analyze_sentiment(text_list):
    if not text_list:
        return "No sentiment data available."

    prompt = f"Analyze sentiment for:\n{text_list}\nProvide short positive/negative/neutral summary."
    result = model.generate_content(prompt)
    return result.text.strip()

def generate_summary(data):
    prompt = f"Generate a detailed market research summary for this data:\n{data}"
    result = model.generate_content(prompt)
    return result.text.strip()
