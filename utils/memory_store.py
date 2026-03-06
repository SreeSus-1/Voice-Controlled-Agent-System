import json
import os

MEMORY_FILE = "memory/conversation_memory.json"
AUDIO_LOG_FILE = "memory/audio_logs.json"

def load_json(path):
    if not os.path.exists(path):
        return []

    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)
    except json.JSONDecodeError:
        return []

def save_json(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

def add_memory(entry):
    data = load_json(MEMORY_FILE)
    data.append(entry)
    save_json(MEMORY_FILE, data)

def add_audio_log(entry):
    data = load_json(AUDIO_LOG_FILE)
    data.append(entry)
    save_json(AUDIO_LOG_FILE, data)

def get_memory():
    return load_json(MEMORY_FILE)

def get_audio_logs():
    return load_json(AUDIO_LOG_FILE)