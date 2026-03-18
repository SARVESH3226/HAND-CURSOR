import streamlit as st
import subprocess
import os
import sys
import signal

st.set_page_config(page_title="Hand Recognition Mouse", page_icon="🖐️", layout="wide")

# Keep track of running process
if "process" not in st.session_state:
    st.session_state.process = None

# Sidebar Menu
menu = st.sidebar.radio("Menu", ["Run Hand Mouse", "About Project"])

if menu == "Run Hand Mouse":
    st.title("🖐️ Hand Recognition Mouse")

    # Start button
    if st.button("▶️ Start Hand Mouse"):
        if st.session_state.process is None or st.session_state.process.poll() is not None:
            try:
                python = sys.executable  # Path to current Python interpreter
                script_path = os.path.join(os.getcwd(), "hand_mouse.py")

                # Launch the process
                st.session_state.process = subprocess.Popen([python, script_path])
                st.success("Hand Mouse started! ✅ Check if your camera window opens.")
            except Exception as e:
                st.error(f"❌ Error starting Hand Mouse: {e}")
        else:
            st.warning("Hand Mouse is already running!")

    # Stop button
    if st.button("⏹️ Stop Hand Mouse"):
        if st.session_state.process is not None and st.session_state.process.poll() is None:
            try:
                st.session_state.process.terminate()  # terminate the process
                st.session_state.process = None
                st.success("Hand Mouse stopped. 🛑")
            except Exception as e:
                st.error(f"❌ Error stopping Hand Mouse: {e}")
        else:
            st.warning("No Hand Mouse process is running.")

elif menu == "About Project":
    st.title("ℹ️ About Project")
    st.write("""
    - **Domain:** Human-Computer Interaction (HCI), Computer Vision, AI  
    - **Requirements:** OpenCV, MediaPipe, PyAutoGUI, Streamlit  
    - **Functionalities:**  
        - Control mouse cursor with hand gestures  
        - Left & Right click using finger gestures  
        - Drag & Drop with pinching gesture  
        - Smooth scrolling using palm tilt  
    - **Use Case:** Accessibility, Touchless Computing, Group Projects  

    **Features:**
    - Move cursor with your hand 🖐️  
    - Left click, right click 👆  
    - Drag and drop ✊  
    - Scrolling 📜  
    """)
