
import tempfile
import pyttsx3
import os


def make_speech(text):

    try:
        fd, path = tempfile.mkstemp(suffix=".wav")
        os.close(fd)

        engine = pyttsx3.init()

        engine.setProperty("rate", 155)
        engine.setProperty("volume", 1.0)

        engine.save_to_file(text, path)
        engine.runAndWait()
        engine.stop()

        if os.path.exists(path) and os.path.getsize(path) > 0:
            return path

        return None

    except Exception as e:
        print("Speech Error:", e)
        return None
