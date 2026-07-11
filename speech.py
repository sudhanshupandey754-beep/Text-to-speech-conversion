from gtts import gTTS
import os


def text_to_speech(text):

    # Create output folder if it does not exist
    if not os.path.exists("output"):
        os.makedirs("output")

    filename = "output/speech.mp3"

    # Convert text to speech
    speech = gTTS(
        text=text,
        lang="en",
        slow=False
    )

    # Save audio
    speech.save(filename)

    return filename
