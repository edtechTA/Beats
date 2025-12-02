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
            .stApp {
                background-color: #0E1117;
                color: #FAFAFA;
            }
            /* Style the Radio Selection Box */
            .stRadio {
                background-color: #161920;
                padding: 30px;
                border-radius: 15px;
                box-shadow: 0 4px 6px rgba(0,0,0,0.3);
            }
            div[data-testid="stMarkdownContainer"] h1 {
                text-align: center;
                font-weight: 300;
                letter-spacing: 2px;
            }
            </style>
            """
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

# 3. Audio Stations Configuration
# Note: Slipstream Music links cannot be embedded directly due to copyright/tech restrictions.
# These links are high-quality, long-duration, royalty-free alternatives.
stations = {
    "☕ Lo-Fi Study (Chill Beats)": "https://assets.mixkit.co/music/preview/mixkit-night-sky-hip-hop-970.mp3",
    "🌙 Lo-Fi Night (Deep Focus)": "https://cdn.pixabay.com/download/audio/2022/05/27/audio_1808fbf07a.mp3?filename=lofi-study-112191.mp3",
    "🌌 Deep Space (Brown Noise)": "https://upload.wikimedia.org/wikipedia/commons/e/e3/Brown_noise.ogg",
    "🌧️ Heavy Rain (Loop)": "https://assets.mixkit.co/sfx/preview/mixkit-light-rain-loop-1253.mp3",
    "🎹 Melancholic Piano": "https://assets.mixkit.co/music/preview/mixkit-silent-descent-614.mp3",
    "🌲 Forest Ambience": "https://assets.mixkit.co/sfx/preview/mixkit-forest-bird-singing-1211.mp3",
    "🌊 Ocean Waves": "https://assets.mixkit.co/sfx/preview/mixkit-sea-waves-loop-1196.mp3"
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
