from gtts import gTTS
import os


def text_to_speech(text):

    
    if not os.path.exists("output"):
        os.makedirs("output")

    filename = "output/speech.mp3"

    
    speech = gTTS(
        text=text,
        lang="en",
        slow=False
    )

    
    speech.save(filename)

    return filename
