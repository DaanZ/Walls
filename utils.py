import os
import base64
import streamlit as st

# ---------- Image Handling ----------
def get_images(folder):
    return [f for f in os.listdir(folder) if f.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))]

@st.cache_resource
def get_base64_of_bin_file(bin_file):
    with open(bin_file, "rb") as f:
        data = f.read()
    return base64.b64encode(data).decode()

def set_image_as_page_bg(img_file):
    ext = img_file.split(".")[-1]
    bin_str = get_base64_of_bin_file(img_file)
    page_bg_img = f"""
    <style>
    html, body, [data-testid="stAppViewContainer"], .stApp {{
        background-image: url("data:image/{ext};base64,{bin_str}");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }}
    [data-testid="stHeader"], [data-testid="stToolbar"] {{
        background: rgba(0,0,0,0);
    }}
    </style>
    """
    st.markdown(page_bg_img, unsafe_allow_html=True)

# ---------- Runescape EXP ----------
def exp_for_level(level: int) -> int:
    exp = 0
    for lvl in range(1, level):
        exp += int(lvl + 300 * (2 ** (lvl / 7.0)))
    return exp // 4

def level_from_exp(exp: int) -> int:
    for level in range(1, 100):  # cap at lvl 99
        if exp < exp_for_level(level + 1):
            return level
    return 99
