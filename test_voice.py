from voice_assistant import make_speech

text = "Hello! A person is standing on the left side. A laptop is in the center."

audio_path = make_speech(text)

if audio_path:
    print("Speech generated successfully!")
    print("Audio file:", audio_path)
else:
    print("Speech generation failed!")