import streamlit as st
import time

def show_flower_video():
    st.video("vid.mp4", autoplay=True, loop=True, muted=True)

def fire_confetti():
    st.balloons()

def play_song():
    audio_file = open("adorn.mp3", "rb")  # local mp3
    audio_bytes = audio_file.read()
    st.audio(audio_bytes, format="mp3",autoplay=True, start_time=23)
    
def home_page():
    st.markdown("<div style='text-align:center'>", unsafe_allow_html=True)
    st.markdown("<h1 style='color:#ed74a3'>Will You Be My Valentine? 💖</h1>", unsafe_allow_html=True)

    st.image("img.png")
    st.markdown("<h5 style='color:#28a745'>Hey Caslee. Every moment with you feels like a dream come true. Will you be my Valentine and make Saturday even more special? 💖</h5>", unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)

    st.write("---")

    if st.button("Yes, I will! ❤️"):
        st.session_state.page = "celebration"
        st.rerun()

    if st.button("No, sorry 😢"):
        st.warning("Choose again😑 Correct this time!")
        time.sleep(10)
        st.rerun()


def celebration_page():
    
    st.markdown(
        "<h1 style='text-align:center; color:#ed74a3;'>Yay! I love you ❤️</h1>",
        unsafe_allow_html=True
    )
    st.markdown("<h5 style='color:#ffffff'>It's a date. Will communicate further details 😌</h5>", unsafe_allow_html=True)
    show_flower_video()
    st.markdown("<h7 style='color:#ffffff'>Click image to activate</h7>", unsafe_allow_html=True)
    play_song()
    fire_confetti()
    
    

    if st.button("Back"):
        st.session_state.page = "home"
        st.rerun()


def main():
    if "page" not in st.session_state:
        st.session_state.page = "home"

    if st.session_state.page == "home":
        home_page()
    else:
        celebration_page()


if __name__ == "__main__":
    main()


