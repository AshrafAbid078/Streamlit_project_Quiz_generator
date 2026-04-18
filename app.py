import streamlit as st
from api_calling import generate_audio_from_text, generate_note_summary, generate_quiz_from_image
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note Summary and Quiz")

st.divider()

with st.sidebar:
    st.header("Upload Images")
    
    uploaded_files = st.file_uploader("Choose images", accept_multiple_files=True, type=["jpg", "jpeg", "png"])
    pil_images = []
    for uploaded_file in uploaded_files:
        image = Image.open(uploaded_file)
        pil_images.append(image)
    if uploaded_files:
        if(len(uploaded_files) > 3):
            st.warning("Please upload at max 3 images.")
        else:
            col = st.columns(len(uploaded_files))
            for idx, file in enumerate(uploaded_files):
                with col[idx]:
                    st.image(file)
                    
    selected_difficulty = st.selectbox("Enter the difficulty level of the quiz", options=["Easy", "Medium", "Hard"], index=None)
    if selected_difficulty :
        st.markdown(f"Selected Difficulty: {selected_difficulty}")
    else:
        st.error("Please select a difficulty level for the quiz.")
        
    st.divider()
    
    pressed = st.button("Click the button to initialize the process", type="primary")
    
    
if pressed:
    if not uploaded_files:
        st.error("Please upload at least one image to proceed.")
    elif len(uploaded_files) > 3:
        st.error("Please upload at max 3 images.")
    elif not selected_difficulty:
        st.error("Please select a difficulty level for the quiz.")
    else:
        
        #Note Summary
        
        with st.container(border=True):
            st.subheader("Your Note ")
            with st.spinner("Generating note summary..."):
                notes = generate_note_summary(pil_images)
                st.markdown(notes)
            
        
        #Audio Generation
        with st.container(border=True):
            st.subheader("Audio Generation")
            with st.spinner("Generating audio..."):
                notes = notes.replace("*", "")
                notes = notes.replace("#", " ")
                notes = notes.replace("- ", "")
                notes = notes.replace("`", "")
                
                generate_audio = generate_audio_from_text(notes)
                st.audio(generate_audio, format='audio/mp3')
                
        #Quiz
        with st.container(border=True):
            st.subheader(f"Quiz - {selected_difficulty}")
            with st.spinner("Generating quiz..."):
                quiz = generate_quiz_from_image(pil_images, selected_difficulty)
                st.markdown(quiz)