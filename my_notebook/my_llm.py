from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import os

# Force-load .env using absolute path
load_dotenv(dotenv_path=r"C:\WORK\Gen AI Development\Customer_Support\my_notebook\.env")

project = os.getenv("GOOGLE_CLOUD_PROJECT")


def get_llm(model: str):
    """
    Factory function returning a Gemini LLM client.
    """
    if not project:
        raise ValueError("GOOGLE_CLOUD_PROJECT is not set in the environment.")

    return ChatGoogleGenerativeAI(
        model=model,
        vertexai=True,
        project=project
    )
