import streamlit as st

# 1. Page Configuration
st.set_page_config(
    page_title="Deep Work Zone",
    page_icon="🎧",
    layout="centered",
    initial_sidebar_state="collapsed"
)

# 2. CSS: Light Mode Design
hide_streamlit_style = """
            <style>
            #MainMenu {visibility: hidden;}
            footer {visibility: hidden;}
            header {visibility: hidden;}
            
            /* Main Background - White */
            .stApp {
                background-color: #FFFFFF;
                color: #262730;
            }
            
            /* Radio Button Box - Light Gray */
            .stRadio {
                background-color: #F0F2F6;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 2px 5px rgba(0,0,0,0.05);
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
# FIX: Switched to Archive.org MP3 links. 
# MP3 is required for Safari/iPhone compatibility (OGG files often fail).
stations = {
    # The one you confirmed works
    "☕ Lo-Fi Study (Chill Beats)": "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3",
    
    # New reliable MP3 links from Archive.org
    "🌧️ Heavy Rain (Loop)": "https://archive.org/download/rain-sound-effect_202104/Rain%20Sound%20Effect.mp3",
    "🚀 Brown Noise (Static)": "https://archive.org/download/brown-noise-2-hours/Brown%20Noise%202%20Hours.mp3",
    "🌲 Forest Ambience": "https://archive.org/download/forest-sounds-nature-sounds-10-minutes/Forest%20Sounds%20Nature%20Sounds%20%2810%20Minutes%29.mp3",
    "🌊 Ocean Waves": "https://archive.org/download/ocean-waves_202012/Ocean%20Waves.mp3",
    "🎻 Classical (Gymnopédie No.1)": "https://archive.org/download/GymnopedieNo1/Gymnopedie%20No%201.mp3"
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
st.caption("🎧 All tracks are now MP3 format for maximum compatibility.")
