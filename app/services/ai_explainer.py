from google import genai
import os

from dotenv import load_dotenv

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_risk_explanation(clause_text):

    prompt = f"""
    You are a legal AI assistant.

    Analyze this legal clause.

    Explain:
    1. Why it may be risky
    2. What legal concern exists

    Keep answer under 50 words.

    Clause:
    {clause_text}
    """

    try:

        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:

        return (
            "AI explanation temporarily unavailable "
            "due to API quota limits."
        )