import ollama
import time

def run_research_agent(topic):
    prompt = f"""
    Explain {topic} in 4 short bullet points only.
    Keep total answer under 80 words.
    """

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}],
        options={"num_predict": 100}
    )

    return {
        "agent": "Research Agent",
        "topic": topic,
        "output": response["message"]["content"],
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }