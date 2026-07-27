from google import genai

from app.config import settings

client = genai.Client(
    api_key=settings.GOOGLE_API_KEY
)


def generate_summary(text: str) -> str:
    """
    Generate a concise summary of a regulatory document.
    """

    prompt = f"""
    You are an expert compliance analyst.

    Summarize the following regulatory document.

    Include:
    - Purpose of the document
    - Important regulations
    - Major compliance requirements
    - Key obligations

    Keep the summary between 200 and 300 words.

    Document:

    {text}
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
    )

    return response.text