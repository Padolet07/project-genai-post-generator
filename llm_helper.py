from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os


load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY is missing. Add it to your .env file.")

llm = ChatGroq(
    groq_api_key=groq_api_key,
    model_name="llama-3.1-8b-instant",
    temperature=0,
)

if __name__ == "__main__":
    response = llm.invoke("What is Machine Learning")
    print(response.content)
