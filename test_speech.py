from speech import text_to_speech


text = input("Enter text: ")

audio_file = text_to_speech(text)


print("Audio generated successfully!")
print("Saved at:", audio_file)
