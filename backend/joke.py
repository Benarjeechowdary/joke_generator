from pathlib import Path

from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / "config.env")

prompt = PromptTemplate.from_template(
    "Generate one funny, family-friendly joke about this topic: {topic}"
)
parser = StrOutputParser()


def generate_joke(topic: str) -> str:
    model = ChatGroq(model="openai/gpt-oss-120B")
    chain = prompt | model | parser
    return chain.invoke({"topic": topic})