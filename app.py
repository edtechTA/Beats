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
# These links use GitHub Raw and SoundJay for maximum reliability.
stations = {
    # 1. The Pixabay link you confirmed works
    "☕ Lo-Fi Study (Chill Beats)": "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3",
    
    # 2. GitHub Raw (Fast, Direct MP3s)
    "🌧️ Heavy Rain (Loop)": "https://raw.githubusercontent.com/brarcher/baby-sleep-sounds/master/app/src/main/res/raw/rain.mp3",
    "🌊 Ocean Waves": "https://raw.githubusercontent.com/brarcher/baby-sleep-sounds/master/app/src/main/res/raw/ocean.mp3",
    "🌲 Forest Ambience": "https://www.soundjay.com/nature/sounds/forest-sound-1.mp3",
    
    # 3. Direct File Hosting
    "🚀 Brown Noise (Static)": "https://raw.githubusercontent.com/brarcher/baby-sleep-sounds/master/app/src/main/res/raw/noise_only.mp3",
    "🎻 Classical (Gymnopédie No.1)": "https://www.mfiles.co.uk/mp3-downloads/erik-satie-gymnopedie-no1.mp3"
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
st.caption("🎧 Select a station and press play. Loops automatically.")
