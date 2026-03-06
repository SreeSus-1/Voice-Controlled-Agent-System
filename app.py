import os
import streamlit as st
import pandas as pd
from orchestrator import run_agents
from utils.speech_to_text import transcribe_audio
from utils.text_to_speech import speak_text
from utils.memory_store import add_audio_log, get_memory
import sounddevice as sd
from scipy.io.wavfile import write

AUDIO_INPUT = "audio/input_audio.wav"
AUDIO_OUTPUT = "audio/response_audio.mp3"

os.makedirs("audio", exist_ok=True)
os.makedirs("memory", exist_ok=True)

import sounddevice as sd
from scipy.io.wavfile import write

def record_audio(filename="audio/input_audio.wav", duration=5, samplerate=16000):
    print("Recording...")
    audio = sd.rec(int(duration * samplerate), samplerate=samplerate, channels=1, dtype="int16")
    sd.wait()
    write(filename, samplerate, audio)
    print("Recording complete.")
    return filename
    
st.title("Voice-Controlled Agent System")

duration = st.slider("Recording Duration (seconds)", 3, 10, 5)

if st.button("Record Voice Input"):
    with st.spinner("Recording audio..."):
        path = record_audio(duration=duration)

    with st.spinner("Transcribing audio..."):
        user_text = transcribe_audio(path)

    st.success("Speech converted to text")
    st.write("Recognized Text:", user_text)

    add_audio_log({
        "audio_file": path,
        "transcribed_text": user_text
    })

    with st.spinner("Running agents..."):
        results = run_agents(user_text)

    st.subheader("Agent Responses")
    for result in results:
        st.markdown(f"### {result['agent']}")
        st.write(f"**Time:** {result['timestamp']}")
        st.write(f"**Output:** {result['output']}")
        st.markdown("---")

    final_text = results[1]["output"]   # speak only summarizer output

    with st.spinner("Generating speech output..."):
        speak_text(final_text, AUDIO_OUTPUT)

    if os.path.exists(AUDIO_OUTPUT):
        audio_bytes = open(AUDIO_OUTPUT, "rb").read()
        st.audio(audio_bytes, format="audio/mp3")

st.subheader("Conversation Memory")
memory = get_memory()
if memory:
    df = pd.DataFrame(memory)
    st.dataframe(df, use_container_width=True)