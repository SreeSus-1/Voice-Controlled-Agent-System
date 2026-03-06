from agents.research_agent import run_research_agent
from agents.summarizer_agent import run_summarizer_agent
from agents.critic_agent import run_critic_agent
from utils.memory_store import add_memory

def run_agents(user_text: str):
    research = run_research_agent(user_text)
    add_memory(research)

    summary = run_summarizer_agent(research["output"])
    add_memory(summary)

    critic = run_critic_agent(research["output"])
    add_memory(critic)

    return [research, summary, critic]