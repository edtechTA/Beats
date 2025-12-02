import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Deep Work Zone",
    page_icon="🎧",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. CSS: Minimalist Design & Hidden Elements
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            
            /* Main Background - Changed to White */
            .stApp {
                background-color: #FFFFFF;
                color: #262730;
            }
            
            /* Style the Radio Selection Box - Changed to Light Gray */
            .stRadio {
                background-color: #F0F2F6;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            }
            
            div[data-testid="stMarkdownContainer"] h1 {
                text-align: center;
                font-weight: 300;
                letter-spacing: 2px;
                color: #000000;
            }
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# 3. Audio Stations Configuration
# UPDATED: All links are now direct MP3s from Pixabay (same source as the one that worked for you).
stations = {
    "☕ Lo-Fi Study (Chill Beats)": "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3",
    "🌙 Lo-Fi Night (Deep Focus)": "https://cdn.pixabay.com/download/audio/2022/01/18/audio_d46e373b75.mp3",
    "🌧️ Heavy Rain (Noise Block)": "https://cdn.pixabay.com/download/audio/2022/07/04/audio_9b659c258e.mp3",
    "🎹 Melancholic Piano": "https://cdn.pixabay.com/download/audio/2022/03/10/audio_c8c8a73467.mp3",
    "🌲 Forest Ambience": "https://cdn.pixabay.com/download/audio/2021/09/06/audio_3345151f15.mp3",
    "🌊 Ocean Waves": "https://cdn.pixabay.com/download/audio/2021/08/09/audio_03d697813a.mp3",
    "🚀 Brown Noise (Static)": "https://cdn.pixabay.com/download/audio/2021/08/09/audio_8ed5400d98.mp3"
}

# 4. App Layout
st.title("DEEP WORK ZONE")
st.write("---")

st.markdown("### 1. Select Environment")

# Radio button for selection
selected_station = st.radio(
    "Choose your soundscape:",
    list(stations.keys()),
    index=0,
    label_visibility="collapsed"
)

st.write("") # Spacer

st.markdown("### 2. Play")

# Audio Player
# 'loop=True' keeps it playing indefinitely
st.audio(stations[selected_station], format="audio/mp3", loop=True)

st.write("---")
st.caption("🎧 Audio loops naturally to block out distractions.")
