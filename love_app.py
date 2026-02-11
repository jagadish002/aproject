import streamlit as st
import time

st.set_page_config(
    page_title="A ♥ J",
    page_icon="❤️",
    layout="centered"
)

# ====================== CUSTOM CSS ======================
st.markdown("""
<style>
/* Hide Streamlit default UI */
#MainMenu, footer, header {visibility: hidden;}
.stAppHeader {display: none;}
div[data-testid="stToolbar"] {display: none;}
div[data-testid="stDecoration"] {display: none;}
div[data-testid="stStatusWidget"] {display: none;}

/* REMOVE TOP WHITE RECTANGLE / GAP */
section.main > div {
    padding-top: 0rem !important;
}
.block-container {
    padding-top: 0rem !important;
    margin-top: -70px !important;
}
div[data-testid="stAppViewContainer"] > .main {
    padding-top: 0rem !important;
}

/* Animated gradient background */
.stApp {
    background: linear-gradient(-45deg, #ff9a9e, #fad0c4, #fbc2eb, #a18cd1);
    background-size: 400% 400%;
    animation: gradient 15s ease infinite;
}

@keyframes gradient {
    0% {background-position: 0% 50%;}
    50% {background-position: 100% 50%;}
    100% {background-position: 0% 50%;}
}

/* Floating hearts */
.floating-hearts {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 1;
}

.floating-heart {
    position: absolute;
    animation: float-up linear infinite;
    opacity: 0.4;
}

@keyframes float-up {
    from {
        transform: translateY(110vh);
    }
    to {
        transform: translateY(-10vh);
    }
}

/* Main card */
.main-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 30px;
    padding: 50px;
    max-width: 700px;
    margin: 20px auto;
    box-shadow: 0 20px 60px rgba(0,0,0,0.3);
    position: relative;
    z-index: 2;
}

/* Title */
.main-title {
    font-size: 56px;
    font-weight: bold;
    text-align: center;
    background: linear-gradient(45deg, #ff0080, #ff8c00, #ff0080);
    background-size: 200% 200%;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradient-text 3s infinite;
    margin-top: -20px;
}

@keyframes gradient-text {
    0% {background-position: 0%;}
    50% {background-position: 100%;}
    100% {background-position: 0%;}
}

/* Love text */
.love-text {
    font-size: 42px;
    font-weight: bold;
    color: #c41e3a;
    text-align: center;
    animation: pulse 2s infinite;
}

@keyframes pulse {
    0%,100% {transform: scale(1);}
    50% {transform: scale(1.05);}
}

/* Heart art */
.heart {
    font-size: 26px;
    color: #ff0066;
    text-align: center;
    font-family: monospace;
    white-space: pre;
    animation: beat 1.5s infinite;
}

@keyframes beat {
    0%,100% {transform: scale(1);}
    50% {transform: scale(1.1);}
}

/* Button */
.stButton > button {
    background: linear-gradient(135deg, #ff0080, #ff8c00);
    color: white;
    font-size: 26px;
    padding: 18px 40px;
    border-radius: 50px;
    border: none;
    width: 100%;
    animation: glow 2s infinite;
}

@keyframes glow {
    0%,100% {box-shadow: 0 0 20px rgba(255,0,128,0.4);}
    50% {box-shadow: 0 0 40px rgba(255,0,128,0.8);}
}

/* Kiss */
.kiss-text {
    font-size: 34px;
    color: #d10056;
    text-align: center;
}

.kiss {
    font-size: 38px;
    animation: bounce 1s infinite;
    display: inline-block;
}

@keyframes bounce {
    50% {transform: translateY(-10px);}
}

/* Final message */
.final-message {
    font-size: 30px;
    text-align: center;
    color: #c41e3a;
    margin-top: 20px;
}
</style>

<!-- Floating Hearts -->
<div class="floating-hearts">
    <span class="floating-heart" style="left:5%; font-size:20px; animation-duration:12s;">♥</span>
    <span class="floating-heart" style="left:15%; font-size:28px; animation-duration:9s;">♥</span>
    <span class="floating-heart" style="left:30%; font-size:22px; animation-duration:14s;">♥</span>
    <span class="floating-heart" style="left:45%; font-size:32px; animation-duration:10s;">♥</span>
    <span class="floating-heart" style="left:60%; font-size:24px; animation-duration:13s;">♥</span>
    <span class="floating-heart" style="left:75%; font-size:30px; animation-duration:8s;">♥</span>
    <span class="floating-heart" style="left:90%; font-size:18px; animation-duration:15s;">♥</span>
</div>

<div class="main-container">
""", unsafe_allow_html=True)

# ====================== CONTENT ======================
st.markdown("<h1 class='main-title'>💖 For My Love 💖</h1>", unsafe_allow_html=True)

start = st.button("💌 Touch Me My Love")

if start:
    placeholder = st.empty()
    messages = [
        "I LOVE You Chellam ♥",
        "I LOVE You Pattu ♥",
        "I LOVE You Thangam ♥",
        "I LOVE You Ennaval ♥",
        "I LOVE You MY Wify ♥"
    ]

    for msg in messages:
        placeholder.markdown(f"<div class='love-text'>{msg}</div>", unsafe_allow_html=True)
        time.sleep(1.4)

    heart_art = [
        "    ♥♥   ♥♥",
        "  ♥♥♥♥♥♥♥♥♥♥",
        " ♥♥♥♥♥♥♥♥♥♥♥♥",
        "  ♥♥♥♥♥♥♥♥♥♥",
        "   ♥♥♥♥♥♥♥♥",
        "    ♥♥♥♥♥♥",
        "     ♥♥♥♥",
        "      ♥♥",
        "       ♥",
        "",
        "    A ♥ J"
    ]

    heart_placeholder = st.empty()
    display = ""
    for line in heart_art:
        display += line + "\n"
        heart_placeholder.markdown(f"<div class='heart'>{display}</div>", unsafe_allow_html=True)
        time.sleep(0.4)

    kiss_placeholder = st.empty()
    kiss_html = "<div class='kiss-text'>UMMMMMMMMMMMMMMMAAAAAAAA</div><div style='text-align:center;'>"
    for _ in range(12):
        kiss_html += "<span class='kiss'>💋</span>"
        kiss_placeholder.markdown(kiss_html + "</div>", unsafe_allow_html=True)
        time.sleep(0.3)

    st.markdown("<div class='final-message'>Forever Yours... ❤️✨</div>", unsafe_allow_html=True)
    st.balloons()

st.markdown("</div>", unsafe_allow_html=True)
