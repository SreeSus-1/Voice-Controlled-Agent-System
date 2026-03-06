import ollama
import time

def run_summarizer_agent(text):
    prompt = f"""
    Summarize in exactly 3 short bullet points.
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
        "agent": "Summarizer Agent",
        "topic": "summary",
        "output": response["message"]["content"],
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }