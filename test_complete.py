from emotion import detect_emotion
from speech import text_to_speech


text = input("Enter text: ")



emotion = detect_emotion(text)


print("--------------------")
print("Emotion:", emotion["label"])
print("Confidence:",
      round(emotion["score"]*100,2),
      "%")
print("--------------------")



audio = text_to_speech(text)


print("Audio saved:", audio)
