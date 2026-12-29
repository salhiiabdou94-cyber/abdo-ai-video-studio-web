import streamlit as st

st.set_page_config(
    page_title="ABDO AI VIDEO STUDIO",
    page_icon="🇹🇳",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #080812, #17102b);
    color: white;
}
h1, h2, p, label {
    color: white !important;
}
.stButton > button {
    width: 100%;
    border-radius: 12px;
    background: linear-gradient(90deg, #7c3aed, #ec4899);
    color: white;
    border: 0;
    padding: 0.8rem;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)

st.markdown(
    "<div style='text-align:center;color:#c4b5fd;font-weight:bold;'>MADE BY ABDO SALHI 🇹🇳</div>",
    unsafe_allow_html=True
)

st.title("🎬 ABDO AI VIDEO STUDIO")
st.caption("Create cinematic videos from your imagination.")

prompt = st.text_area(
    "Describe your video",
    placeholder="A cinematic scene...",
    height=140
)

st.selectbox("Video duration", ["5 seconds"])

if st.button("✨ GENERATE VIDEO"):
    if not prompt.strip():
        st.warning("Please enter a video prompt.")
    else:
        st.info("Your prompt is ready. Video engine is not connected yet.")

st.divider()
st.subheader("🎥 Video Preview")
st.caption("Your generated video will appear here.")
