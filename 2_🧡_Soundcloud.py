import streamlit as st
import webbrowser
from streamlit_extras.app_logo import add_logo
import streamlit.components.v1 as components
from streamlit_player import st_player

page_bg_img = """
<style>
div.stButton > button:first-child {
    all: unset;
    width: 300px;
    height: 60px;
    font-size: 32px;
    background: transparent;
    border: none;
    position: relative;
    color: #f0f0f0;
    cursor: pointer;
    z-index: 1;
    padding: 10px 20px;
    display: flex;
    align-items: center;
    justify-content: center;
    white-space: nowrap;
    user-select: none;
    -webkit-user-select: none;
    touch-action: manipulation;

}
div.stButton > button:before, div.stButton > button:after {
    content: '';
    position: absolute;
    bottom: 0;
    right: 0;
    z-index: -99999;
    transition: all .4s;
}

div.stButton > button:before {
    transform: translate(0%, 0%);
    width: 100%;
    height: 100%;
    background: #331400;
    border-radius: 10px;
}
div.stButton > button:after {
  transform: translate(10px, 10px);
  width: 35px;
  height: 35px;
  background: #ffffff15;
  backdrop-filter: blur(5px);
  -webkit-backdrop-filter: blur(5px);
  border-radius: 50px;
}

div.stButton > button:hover::before {
    transform: translate(5%, 20%);
    width: 110%;
    height: 110%;
}


div.stButton > button:hover::after {
    border-radius: 10px;
    transform: translate(0, 0);
    width: 100%;
    height: 100%;
}

div.stButton > button:active::after {
    transition: 0s;
    transform: translate(0, 5%);
}

[data-testid="stAppViewContainer"] {
background-image: url("https://images.unsplash.com/photo-1592838890225-2c052fa0cf34?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1470&q=80");
background-size: cover;
background-position: top left;
background-repeat: no-repeat;
background-attachment: local;
}

[data-testid="stSidebar"] > div:first-child {
background-position: center; 
background-repeat: no-repeat;
background-attachment: fixed;
background : black;
}

[data-testid="stHeader"] {
background: rgba(0,0,0,0);
}

[data-testid="stToolbar"] {
right: 2rem;
}
</style>
"""
add_logo("https://github.com/NebulaTris/vibescape/blob/main/logo.png?raw=true")

st.markdown(page_bg_img, unsafe_allow_html=True)
st.title("🧡 EMO-Soundcloud")
st.markdown(''':orange[**Note : It is recommended that you scan your face , for EMO to groove with you!**]''')
st.sidebar.success("Soundcloud has been selected as your music player.")
st.sidebar.text("MUSIC")

current_emotion = "Neutral"

# 1. Check if the EMOTION key is missing. This handles skipped scans, failed scans, and direct navigation.
if "emotion" not in st.session_state:
    
    # Prompt user for manual selection
    st.write("**Looks like you have skipped the face scan on the homepage or the scan failed. Please choose your vibe manually for Vibescape to groove with you!**")
    
    # Use st.selectbox to get the manual choice
    option = st.selectbox(
        'What\'s your vibe today?',
        ('Happy', 'Sad', 'Angry','Fear','Surprise','Neutral'),
        key="soundcloud_manual_vibe" # Added key for uniqueness
    )
    
    # Set the session state based on the manual selection
    # Using the option directly is clean since the option names match the emotion names
    st.session_state["emotion"] = option
    current_emotion = option # Set the local variable
    
else:
    # 2. Emotion was successfully captured on the Homepage OR manually set on a previous rerun
    current_emotion = st.session_state["emotion"]

# Now, we are GUARANTEED to have a value in current_emotion
st.write("You current emotion is: " , current_emotion)

col1, col2 = st.columns(2)

with col1:
    hindi = st.button("Hindi")
    if hindi:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/miss_happy/sets/hindi-songs")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/aryan-ambuj-752291555/sets/sad-hindi-songs-a-little")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/user-905375441/sets/hindi-rap-songs")
        elif current_emotion == "Fear":
            st_player("https://soundcloud.com/narendraswapnil/sets/aavirbhaav-a-hindi-horror")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/maryam-zeb-592867892/sets/hot-hindi-hits-2010-2020")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/user635881277/sets/hindi-hits")
        else:
            st_player("hhttps://soundcloud.com/user635881277/sets/hindi-hits")

    malayalam = st.button("Malayalam")
    if malayalam:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/user-955990383/sets/malayalam-songs?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/nath-s-113579461/sets/sad-feeling-songs-tamil?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/muhammed-nihal-924554805/sets/latest-malayalam-songs-2025?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        elif current_emotion == "Fear":
            st.write("No such playlist found , hence default playlist is being played.")
            st_player("https://soundcloud.com/skr_sk_7117/sets/malayalam-songs?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/nath-s-113579461/sets/malayalam-romantic-songs?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/mycupofmusic/sets/malayalam-songs?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
        else:
            st_player("https://soundcloud.com/aromal-a-81727143/sets/latest-malayalam-songs-2025?utm_source=clipboard&utm_medium=text&utm_campaign=social_sharing")
    
    marathi = st.button("Marathi")
    if marathi:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/mahesh-gaikwad-301342141/sets/dj-marathi-song")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/ghostblogger/break-up-ke-baad-marathi-song")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/sandip-vadde-915668005/sets/marathi-rap")
        elif current_emotion == "Fear":
            st.write("No such playlist found , hence default playlist is being played.")
            st_player("https://soundcloud.com/shrawan-paradkar/sets/marathi-songs")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/mahesh-gaikwad-301342141/sets/dj-marathi-song")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/shrawan-paradkar/sets/marathi-songs")
        else:
            st_player("https://soundcloud.com/shrawan-paradkar/sets/marathi-songs")
   
with col2:
   english = st.button("English")
   if english:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/gabriela-astudillo-398435247/sets/happy-english-music")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/jishnu-rajwani-695997535/sets/famous-english-sad-songs-of")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/thomashayden/sets/tech-house-vibes-only")
        elif current_emotion == "Fear":
            st_player("https://soundcloud.com/tito-tito-675324717/sets/horror-english")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/manea-claudia/sets/top-love-songs-2022-playlist-1")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/sejal-agarkar/sets/english-songs-hits")
        else:
            st_player("https://soundcloud.com/mona-khaled-858700005/sets/english-cringe")
            
   punjabi = st.button("Punjabi")
   if punjabi:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/danyal-safir/sets/punjabi-party-songs-2022")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/tania-tania-658084779/sets/best-punjabi-sad-songs-2023")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/jas-singh-31/sets/gym-punjabi-playlist")
        elif current_emotion == "Fear":
            st_player("https://soundcloud.com/user-94762183/timmy-trumpet-punjabi-x-code_pandorum-murda-fvck-riddim-x-horror-noise-ofdts-mashup")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/itslovesmusic/sets/top-50-punjabi-songs-2022-1")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/tania-tania-658084779/sets/best-punjabi-hits-songs-2023")
        else:
            st_player("https://soundcloud.com/gvdotbnerxpu/sets/bad-punjabi-remix")
            
   telugu = st.button("Telugu")
   if telugu:
        if current_emotion == "Happy":
            st_player("https://soundcloud.com/sumit-indoria/sets/telugu-party-time")
        elif current_emotion == "Sad":
           st_player("https://soundcloud.com/user-738522704/sets/sad-telugu-songs")
        elif current_emotion == "Angry":
            st_player("https://soundcloud.com/user-692822299/sets/telugu-workout-remix")
        elif current_emotion == "Fear":
            st.write("No such playlist found , hence default playlist is being played.")
            st_player("https://soundcloud.com/vinod-kumar-761560211/sets/telugu-songs-regular-update")
        elif current_emotion == "Surprise":
            st_player("https://soundcloud.com/vinod-kumar-761560211/sets/telugu-songs-regular-update")
        elif current_emotion == "Neutral":
            st_player("https://soundcloud.com/vinod-kumar-761560211/sets/telugu-songs-regular-update")
        else:
            st.write("No such playlist found , hence default playlist is being played.")
            st_player("https://soundcloud.com/vinod-kumar-761560211/sets/telugu-songs-regular-update")
   