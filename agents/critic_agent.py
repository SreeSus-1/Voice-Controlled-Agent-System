import ollama
import time

def run_critic_agent(text):
    prompt = f"""
    Give only 3 very short weaknesses for this content.
    Keep total answer under 60 words.

    Content:
    {text[:500]}
    """

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}],
        options={"num_predict": 80}
    )

    return {
        "agent": "Critic Agent",
        "topic": "evaluation",
        "output": response["message"]["content"],
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }