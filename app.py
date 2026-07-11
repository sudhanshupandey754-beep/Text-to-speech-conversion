import streamlit as st
import pandas as pd
import plotly.express as px

from emotion import detect_emotion, get_all_emotions
from speech import text_to_speech


# ---------------------------------
# Page Configuration
# ---------------------------------

st.set_page_config(
    page_title="Emotion Based TTS",
    page_icon="😊",
    layout="wide"
)


# ---------------------------------
# Custom CSS Styling
# ---------------------------------

st.markdown(
    """
    <style>

    .stApp {
    background-color: #0E1117;
     }

    h1 {
    color: #00FFFF;
      }


    h2 {
        color: #333333;
    }


    .stButton button {

        background-color: #4B0082;
        color: white;
        border-radius: 10px;
        height: 3em;
        width: 100%;
        font-size: 18px;

    }


    .stButton button:hover {

        background-color: #6A0DAD;
        color:white;

    }


    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------
# Sidebar
# ---------------------------------

with st.sidebar:

    try:
        st.image(
            "assets/logo.png",
            width=150
        )

    except:
        st.write("😊")


    st.title(
        "About Project"
    )


    st.write(
        """
        **Emotion Based Text-to-Speech Converter**

        This AI application:

        🧠 Detects emotions from text

        🔊 Converts text into speech

        📊 Displays emotion analysis


        **Technologies Used**

        • Python  
        • NLP  
        • Transformers  
        • Streamlit  
        • gTTS  


        **AI Model**

        DistilRoBERTa Emotion Model

        """
    )


    st.info(
        "Semester Project"
    )


# ---------------------------------
# Emotion Icons
# ---------------------------------

emotion_icons = {

    "joy": "😊",
    "sadness": "😢",
    "anger": "😠",
    "fear": "😨",
    "love": "❤️",
    "surprise": "😲",
    "neutral": "😐"

}


# ---------------------------------
# Header
# ---------------------------------

st.title(
    "😊 Emotion Based Text-to-Speech Converter"
)


st.markdown(
    """
    <h4 style='text-align:center'>
    AI powered application that detects emotions
    from text and generates speech.
    </h4>
    """,
    unsafe_allow_html=True
)


st.divider()


# ---------------------------------
# Feature Cards
# ---------------------------------

col1, col2, col3 = st.columns(3)


with col1:
    st.success(
        "🤖 AI Model\n\nEmotion Detection"
    )


with col2:
    st.info(
        "🧠 NLP\n\nText Understanding"
    )


with col3:
    st.warning(
        "🔊 TTS\n\nSpeech Generation"
    )


st.divider()


# ---------------------------------
# Text Input
# ---------------------------------

st.subheader(
    "📝 Enter Your Text"
)


text = st.text_area(
    "",
    height=150,
    placeholder=
    "Example: I am excited about my new project!"
)



# ---------------------------------
# Analyze Button
# ---------------------------------

if st.button("🔍 Analyze & Speak"):


    if text.strip() == "":

        st.warning(
            "Please enter some text."
        )


    else:


        # -----------------------------
        # Emotion Detection
        # -----------------------------

        result = detect_emotion(text)


        emotion = result["label"]

        confidence = result["score"]


        emoji = emotion_icons.get(
            emotion,
            "🙂"
        )


        # -----------------------------
        # Emotion Display
        # -----------------------------

        st.subheader(
            "Detected Emotion"
        )


        col1, col2 = st.columns(2)


        with col1:

            st.success(
                f"{emoji} {emotion.capitalize()}"
            )


        with col2:

            st.info(
                f"{confidence*100:.2f}% Confidence"
            )


        st.progress(
            float(confidence)
        )


        # -----------------------------
        # Chart
        # -----------------------------

        st.subheader(
            "📊 Emotion Probability Analysis"
        )


        all_emotions = get_all_emotions(text)


        df = pd.DataFrame(
            all_emotions
        )


        df["score"] = df["score"] * 100


        fig = px.bar(
            df,
            x="label",
            y="score",
            color="label",
            text="score",
            title="Emotion Scores (%)"
        )


        fig.update_traces(
            texttemplate="%{text:.2f}%",
            textposition="outside"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


        # -----------------------------
        # Text To Speech
        # -----------------------------

        st.subheader(
            "🔊 Generated Speech"
        )


        audio_file = text_to_speech(text)


        st.audio(
            audio_file
        )


        # Download Button

        with open(audio_file, "rb") as file:

            st.download_button(
                label="⬇ Download MP3",
                data=file,
                file_name="emotion_speech.mp3",
                mime="audio/mp3"
            )


# ---------------------------------
# Footer
# ---------------------------------

st.divider()


st.markdown(
    """
    <center>
    Developed using Python | NLP | Deep Learning | Streamlit
    </center>
    """,
    unsafe_allow_html=True
)