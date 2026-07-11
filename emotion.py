from transformers import pipeline


classifier = pipeline(
    "text-classification",
    model="j-hartmann/emotion-english-distilroberta-base",
    top_k=None
)


def detect_emotion(text):

    result = classifier(text)[0]

    emotion = max(
        result,
        key=lambda x: x["score"]
    )

    return emotion



def get_all_emotions(text):

    result = classifier(text)[0]

    return result