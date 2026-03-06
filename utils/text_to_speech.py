import pyttsx3

engine = pyttsx3.init()

def speak_text(text: str, output_file: str = None):
    if output_file:
        engine.save_to_file(text, output_file)
        engine.runAndWait()
    else:
        engine.say(text)
        engine.runAndWait()