import os

from crewai import Agent
from crewai.llm import LLM
from dotenv import load_dotenv

load_dotenv()

llm = LLM(
    model=os.getenv("OPENROUTER_MODEL"),
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY"),
    temperature=0.5,
    max_tokens=400
)

multi_purpose_agent = Agent(
    role="AI Content Specialist",
    goal="Perform content moderation and content generation tasks accurately.",
    backstory=(
        "You are a highly capable AI assistant skilled in text analysis, "
        "moderation, summarization, and creative writing."
    ),
    verbose=True,
    allow_delegation=False,
    llm=llm
)