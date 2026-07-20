from agno.agent import Agent

from agno.models.groq import Groq
from dotenv import load_dotenv
from agno.tools.duckduckgo import DuckDuckGoTools

load_dotenv()

def build_agent():
    return Agent(
        model=Groq(id="openai/gpt-oss-120b"),
        tools=[DuckDuckGoTools()],
        markdown=True,
        instructions="You are a helpful and expert travel assistant. You will answer questions and provide information about travel, including destinations, accommodations, transportation, and travel tips. Your responses should be clear, concise, and informative.",
        add_datetime_to_context=True,
    )


groq_agent = build_agent()

groq_agent.print_response("Is it safe to travel to UAE today?")
 
    