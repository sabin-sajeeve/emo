from pathlib import Path
#Imports for streamlit
import streamlit as st
import av
import cv2
from streamlit_webrtc import (
    RTCConfiguration,
    VideoProcessorBase,
    WebRtcMode,
    webrtc_streamer,
)
from streamlit_extras.switch_page_button import switch_page
from streamlit_extras.app_logo import add_logo

#Imports for ml model
import numpy as np
import mediapipe as mp
from keras.models import load_model

@st.cache_resource
def load_emotion_model(path):
    """Loads the Keras model once and caches it."""
    return load_model(path)

@st.cache_resource
def load_emotion_labels(path):
    """Loads the NumPy labels once and caches it."""
    return np.load(path)

@st.cache_resource
def init_holistic():
    """Initializes the computationally expensive MediaPipe Holistic object once."""
    return mp.solutions.holistic.Holistic()

st.set_page_config(
    page_title="EMO",
    page_icon="🎵",
)

page_bg_img = """
<style>

div.stButton > button:first-child {
    all: unset;
    width: 120px;
    height: 40px;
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
    background: #0f001a;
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
background-image: url("https://images.unsplash.com/photo-1613327986042-63d4425a1a5d?ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D&auto=format&fit=crop&w=1470&q=80");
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
st.title("EMO 🎶")
st.sidebar.success("Select a page below.")
st.sidebar.text("MUSIC")

st.markdown("**Get ready for a whirlwind of emotions and music")


RTC_CONFIGURATION = RTCConfiguration(
    {"iceServers": [{
        "urls": ["stun:stun.l.google.com:19302"]
    }]})

# CWD path
HERE = Path(__file__).parent

model = load_emotion_model("model.h5")
label = load_emotion_labels("label.npy")
holis = init_holistic()

holistic = mp.solutions.holistic
hands = mp.solutions.hands
drawing = mp.solutions.drawing_utils

if "run" not in st.session_state:
    st.session_state["run"] = ""

run = np.load("emotion.npy")[0]

try:
    emotion = np.load("emotion.npy")[0]
except:
    emotion = ""

    
class EmotionProcessor(VideoProcessorBase):
    def recv(self, frame: av.VideoFrame) -> av.VideoFrame:
        frm = frame.to_ndarray(format="bgr24")
        frm = cv2.flip(frm, 1)  
        res = holis.process(cv2.cvtColor(frm, cv2.COLOR_BGR2RGB))
        
        lst = []
        if res.face_landmarks:
            for i in res.face_landmarks.landmark:
                lst.append(i.x - res.face_landmarks.landmark[1].x)
                lst.append(i.y - res.face_landmarks.landmark[1].y)
        
            if res.left_hand_landmarks:
                for i in res.left_hand_landmarks.landmark:
                    lst.append(i.x - res.left_hand_landmarks.landmark[8].x)
                    lst.append(i.y - res.left_hand_landmarks.landmark[8].y)
            else:
                for i in range(42):
                    lst.append(0.0)
        
            if res.right_hand_landmarks:
                for i in res.right_hand_landmarks.landmark:
                    lst.append(i.x - res.right_hand_landmarks.landmark[8].x)
                    lst.append(i.y - res.right_hand_landmarks.landmark[8].y)
            else:
                for i in range(42):
                    lst.append(0.0)
        
            lst = np.array(lst).reshape(1, -1)
        
            pred = label[np.argmax(model.predict(lst))]
            print(pred)
            cv2.putText(frm, pred, (50,50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)
            
            np.save("emotion.npy",np.array([pred]))
            
            emotion = pred
       
        drawing.draw_landmarks(frm, res.face_landmarks, holistic.FACEMESH_CONTOURS)
        drawing.draw_landmarks(frm, res.left_hand_landmarks, hands.HAND_CONNECTIONS) 
        drawing.draw_landmarks(frm, res.right_hand_landmarks, hands.HAND_CONNECTIONS)
    
        return av.VideoFrame.from_ndarray(frm, format="bgr24")
    


# Tweak constraints to request a lower, safer resolution (e.g., 320x240)
# This reduces the chance of the hardware/driver timing out.
WEBRTC_CONSTRAINTS = {
    "video": {
        "width": {"ideal": 320},
        "height": {"ideal": 240},
        "frameRate": {"ideal": 15}, # Try to ask for a lower frame rate
    },
    "audio": False,
}

webrtc_streamer(
    key="key", 
    desired_playing_state=st.session_state.get("run", "") == "true", 
    mode=WebRtcMode.SENDRECV, 
    rtc_configuration=RTC_CONFIGURATION, 
    video_processor_factory=EmotionProcessor, 
    media_stream_constraints=WEBRTC_CONSTRAINTS, # Use the new, safer constraints
    async_processing=True
)


# ... (webrtc_streamer function call ends here) ...

col1, col2, col6 = st.columns([1, 1, 1])

with col1:
    start_btn = st.button("Start")
with col6:
    stop_btn = st.button("Stop")

# --- 1. Handle Button Clicks ---

# We use a temporary session key to store the *last detected emotion* # before the camera closes, as the file logic is complex.
if start_btn:
    st.session_state["run"] = "true"
    # Clear session state emotion for the new scan
    st.session_state["detected_emotion"] = ""
    st.session_state["emotion"] = "" 
    # Clear emotion.npy file on START
    try:
        np.save("emotion.npy", np.array([""]))
    except:
        pass
    st.experimental_rerun()

if stop_btn:
    # On STOP, we assume the last emotion saved to file is the one we want.
    # We load it one last time before setting the run state to false.
    try:
        # Load the last saved emotion from the file.
        last_detected_emotion = np.load("emotion.npy")[0]
        # Store it in a dedicated session state key
        st.session_state["detected_emotion"] = last_detected_emotion
    except:
        st.session_state["detected_emotion"] = "" # Fallback if file is empty
        
    st.session_state["run"] = "false"
    st.experimental_rerun()

# --- 2. Logic to Show Results and Navigation ---

# This runs after the rerun caused by the 'Stop' button.
# It checks if the camera is stopped AND we have a detected emotion to display.

is_camera_stopped = st.session_state.get("run") == "false"
detected_emotion_val = st.session_state.get("detected_emotion")

if is_camera_stopped and detected_emotion_val and detected_emotion_val != "":
    
    # Finalize the 'emotion' key used by the player pages
    st.session_state["emotion"] = detected_emotion_val
    
    st.success("Your current emotion is: " + detected_emotion_val)
    st.subheader("Choose your streaming service")
    
    # 3. Navigation Buttons
    col3, col4, col5 = st.columns(3)

    with col4:
        btn = st.button("Spotify")
        if btn:
            switch_page("Spotify")

    with col5:
        btn2 = st.button("Youtube")
        if btn2:
            switch_page("Youtube")

    with col3:
        btn3 = st.button("Soundcloud")
        if btn3:
            switch_page("Soundcloud")