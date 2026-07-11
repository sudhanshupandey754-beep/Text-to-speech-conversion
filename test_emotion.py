from emotion import detect_emotion


text = input("Enter text: ")

result = detect_emotion(text)


print("Emotion:", result["label"])
print("Confidence:", result["score"])
