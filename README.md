# Voice-Controlled-Agent-System
Enable voice input to interact with agents using speech-to-text


# Voice-Controlled Agent System

This project demonstrates a voice-enabled multi-agent AI system where users can interact with AI agents using speech. The system converts spoken input into text, processes the request through multiple AI agents, and returns a spoken response.

The project showcases how speech interfaces can be integrated with AI agents and persistent memory to create more natural human-AI interactions.

--------------------------------------------------

PROJECT GOAL

Build a system that allows users to:

- Speak a query through the microphone
- Convert speech into text using speech-to-text
- Send the text to multiple AI agents
- Generate structured agent responses
- Convert the final response back into speech
- Store conversation history as persistent memory

--------------------------------------------------

SYSTEM WORKFLOW

Voice Input
    |
    v
Speech Recording
    |
    v
Speech-to-Text (Whisper)
    |
    v
Agent Orchestrator
    |
    |---- Research Agent
    |---- Summarizer Agent
    |---- Critic Agent
    |
    v
Persistent Memory Storage
    |
    v
Text-to-Speech Response
    |
    v
Audio Output to User

--------------------------------------------------

AGENTS IN THE SYSTEM

Research Agent
- Collects background knowledge about the spoken topic
- Produces structured research insights

Summarizer Agent
- Condenses the research output
- Produces concise summaries

Critic Agent
- Evaluates the research results
- Identifies weaknesses or limitations

Each agent contributes to the final response while all outputs are stored in memory.

--------------------------------------------------

KEY FEATURES

Voice Interaction
Users interact with the system using speech.

Speech-to-Text Processing
Voice input is converted into text using Whisper.

Multi-Agent AI Workflow
Multiple agents collaborate to process the query.

Text-to-Speech Response
Agent responses are converted back to speech.

Persistent Memory
All interactions are stored for future reference.

Conversation History
Users can view previous agent responses.

--------------------------------------------------

TECH STACK

Python  
Streamlit  
Whisper (Speech-to-Text)  
pyttsx3 (Text-to-Speech)  
Ollama (Local LLM runtime)  
Mistral / LLaMA models  
JSON (Persistent memory storage)

--------------------------------------------------

PROJECT STRUCTURE

voice-controlled-agent-system
|
|-- agents
|     |-- research_agent.py
|     |-- summarizer_agent.py
|     |-- critic_agent.py
|
|-- audio
|     |-- input_audio.wav
|     |-- response_audio.wav
|
|-- memory
|     |-- conversation_memory.json
|     |-- audio_logs.json
|
|-- utils
|     |-- speech_to_text.py
|     |-- text_to_speech.py
|     |-- memory_store.py
|
|-- orchestrator.py
|-- app.py
|-- requirements.txt
|-- README.md

--------------------------------------------------

INSTALLATION

Clone the repository

git clone https://github.com/YOUR_USERNAME/voice-controlled-agent-system.git

Navigate to the project folder

cd voice-controlled-agent-system

Create a virtual environment

python -m venv venv

Activate the environment

Windows:
venv\Scripts\activate

Install dependencies

pip install -r requirements.txt

--------------------------------------------------

RUNNING THE LLM

Install Ollama and run a local model:

ollama run mistral

You can also use a lighter model for faster performance:

ollama run phi3

--------------------------------------------------

RUNNING THE APPLICATION

Start the Streamlit application:

streamlit run app.py

Open the browser at:

http://localhost:8501

--------------------------------------------------

HOW TO USE

1. Click "Record Voice Input"
2. Speak a query into the microphone
3. Speech is converted into text
4. AI agents process the request
5. The system generates responses from multiple agents
6. The final response is spoken back to the user
7. The conversation is saved in persistent memory

--------------------------------------------------

CONVERSATION MEMORY

The system maintains persistent memory using JSON storage.

Stored information includes:

- Agent name
- Topic processed
- Agent output
- Timestamp

Memory is stored in:

memory/conversation_memory.json

This allows the system to maintain conversation history and enables future context-aware interactions.

--------------------------------------------------
