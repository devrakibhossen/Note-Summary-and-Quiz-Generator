import streamlit as st
from api_calling import note_generator,audio_transcription,quiz_generator
from PIL import Image

st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate Note summary and Quizzes")
st.divider()

with st.sidebar:
    st.header("Controls")
    ## wrok with images
    images = st.file_uploader(
        "Upload the photos of your note",
        type=["jpg","jpeg","png"],
        accept_multiple_files = True
    )
    pil_images = []
    for img in images:
        pil_img = Image.open(img)
        pil_images.append(pil_img)

    if images:
        if len(images) > 3:
            st.error("Upload at max 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))
            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    # difficulty
    selected_options = st.selectbox(
        "Enter the difficulty of your quiz",
        ("Easy","Medium","Hard"),
        index=None
    )
    # if selected_options:
    #     st.markdown(f"You selected {selected_options} as difficulty of your")
    # else:
    #     st.error("You must select a option")


    pressed = st.button("Click the button to initiate AI",type="primary")


if pressed:
    if not images:
        st.error("You must upload 1 image")
    if not selected_options:
        st.error("You must select a difficulty")

    if images and selected_options:
        #note
        with st.container(border=True):
            st.subheader("Your Note")
            with st.spinner("Ai is writing notes for you"):
                generated_notes = note_generator(pil_images)
                st.markdown(generated_notes)
        #audio
        with st.container(border=True):
            st.subheader("Audio Transcription")
            with st.spinner("Ai is creating audio for you"):
                generated_notes = generated_notes.replace("#","")
                generated_notes = generated_notes.replace("*","")
                generated_notes = generated_notes.replace("-","")
                generated_notes = generated_notes.replace("`","")
                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)

        #quiz
        with st.container(border=True):
            st.subheader(f"Quiz ({selected_options}) difficulty")
            with st.spinner("Ai is creating quizzes for you"):
                quizzes = quiz_generator(pil_images,selected_options)
                st.markdown(quizzes)