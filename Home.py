import time
import streamlit as st
from utils import get_images, set_image_as_page_bg, exp_for_level, level_from_exp

# Path to your images folder
IMAGE_FOLDER = "images"

# Session state init
if "selected_image" not in st.session_state:
    st.session_state.selected_image = None
if "exp" not in st.session_state:
    st.session_state.exp = 0
if "level" not in st.session_state:
    st.session_state.level = 1

st.set_page_config(layout="wide")

if st.session_state.selected_image is None:
    st.title("Select a Background Image")
    images = get_images(IMAGE_FOLDER)
    if not images:
        st.error("No images found in the 'images' folder.")
    else:
        cols = st.columns(4)
        for idx, img_file in enumerate(images):
            img_path = f"{IMAGE_FOLDER}/{img_file}"
            with cols[idx % 4]:
                st.image(img_path, use_container_width=True)
                if st.button("Start", key=img_path):
                    st.session_state.selected_image = img_path
                    st.session_state.exp = 0
                    st.session_state.level = 1
                    st.rerun()

else:
    # Background
    set_image_as_page_bg(st.session_state.selected_image)

    # Top UI
    col1, col2 = st.columns([5, 1])
    with col1:
        st.subheader("🏅 Progression")
    with col2:
        if st.button("⬅ Back to Selection"):
            st.session_state.selected_image = None
            st.rerun()

    # CSS for fixed bottom HUD
    st.markdown(
        """
        <style>
        .exp-bar-container {
            position: fixed;
            bottom: 0;
            left: 0;
            width: 100%;
            background: rgba(0,0,0,0.5);
            padding: 10px;
            z-index: 100;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Update EXP
    st.session_state.exp += 1
    st.session_state.level = level_from_exp(st.session_state.exp)
    exp_for_next = exp_for_level(st.session_state.level + 1)
    exp_current = exp_for_level(st.session_state.level)
    progress = (st.session_state.exp - exp_current) / (exp_for_next - exp_current)

    # Bottom HUD
    st.markdown('<div class="exp-bar-container">', unsafe_allow_html=True)
    st.write(f"**Level {st.session_state.level}** | EXP: {st.session_state.exp}")
    st.progress(progress)
    st.markdown('</div>', unsafe_allow_html=True)

    # Auto refresh
    time.sleep(1)
    st.rerun()
