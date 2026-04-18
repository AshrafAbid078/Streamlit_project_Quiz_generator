from google import genai
from gtts import gTTS
import io   
from dotenv import load_dotenv

import os
load_dotenv()

API_KEY = os.getenv("API_KEY")

# Initialize the GenAI client with the API key
client = genai.Client(api_key=API_KEY)

#note summary generation
def generate_note_summary(images):
    prompt = "Generate a summary of the notes in the images. The summary should be at most 100 words and should capture the main points and key information from the notes. The summary should be concise and easy to understand, providing a clear overview of the content in the images. Please ensure that the summary is well-structured and highlights the most important aspects of the notes."
    res = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[images, prompt ]
    )
    return res.text

#Audio generation
def generate_audio_from_text(text):
    speech = gTTS(text=text, lang='en', slow=False)
    audio_buffer = io.BytesIO()
    speech.write_to_fp(audio_buffer)
    return audio_buffer.getvalue()

def generate_quiz_from_image(image, difficulty):
    prompt = f"Generate 3 quiz questions based on the content of the image. The quiz should be of {difficulty} difficulty level and should consist of multiple-choice questions. Each question should have four options, with only one correct answer. Please ensure that the questions are clear and concise, and that the correct answer is clearly indicated."
    res = client.models.generate_content(
        model="gemini-3-flash-preview",
        contents=[image, prompt ]
    )
    return res.text
    