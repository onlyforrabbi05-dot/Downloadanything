import streamlit as st
import yt_dlp
import requests
import os

# ১. পেজ সেটআপ এবং কিউট ডিজাইন (CSS)
st.set_page_config(page_title="জাদুকরী ডাউনলোডার 🌈", page_icon="🦄")

st.markdown("""
    <style>
    .stApp {
        background-color: #FFDEE9;
        background-image: linear-gradient(0deg, #FFDEE9 0%, #B5FFFC 100%);
    }
    .main-box {
        background: white;
        padding: 30px;
        border-radius: 40px;
        border: 6px solid #FF69B4;
        text-align: center;
        box-shadow: 0 15px 0px #ff9ecd;
    }
    h1 { color: #FF1493 !important; font-family: 'Comic Sans MS', cursive; }
    .stButton>button {
        background: #FFD700 !important;
        color: #555 !important;
        font-size: 20px !important;
        font-weight: bold !important;
        border-radius: 30px !important;
        border: none !important;
        box-shadow: 0 8px 0px #c2a300 !important;
    }
    </style>
    """, unsafe_allow_html=True)

# ২. UI এলিমেন্ট
st.markdown('<div class="main-box">', unsafe_allow_html=True)
st.title("🌈 জাদুকরী ডাউনলোডার 🦄")
st.write("**তোমার প্রিয় ভিডিও বা ছবির লিংকটি নিচে দাও!**")

url = st.text_input("", placeholder="এখানে লিংক পেস্ট করো... ✨")

if st.button("ডাউনলোড করো! 🚀"):
    if url:
        try:
            with st.spinner("জাদু চলছে... একটু অপেক্ষা করো! 🍭"):
                # সোশ্যাল মিডিয়া ডাউনলোডার (yt-dlp)
                if any(x in url for x in ["youtube", "fb", "instagram", "tiktok"]):
                    ydl_opts = {'format': 'best', 'outtmpl': 'magic_file.%(ext)s'}
                    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                        info = ydl.extract_info(url, download=True)
                        filename = ydl.prepare_filename(info)
                    
                    with open(filename, "rb") as f:
                        st.download_button("ফাইলটি সেভ করো 🍦", f, file_name=filename)
                    st.success("কাজ হয়ে গেছে! 🎉")
                
                # ডিরেক্ট ফাইল (PDF/Photo)
                else:
                    response = requests.get(url)
                    name = url.split("/")[-1] or "magic_file"
                    with open(name, "wb") as f:
                        f.write(response.content)
                    with open(name, "rb") as f:
                        st.download_button("ফাইলটি সেভ করো 🍦", f, file_name=name)
                    st.success("ডাউনলোড রেডি! 🎈")
        except Exception as e:
            st.error(f"ওহ না! একটু সমস্যা হয়েছে।")
    else:
        st.warning("আগে একটি লিংক দাও বন্ধু! 😊")
st.markdown('</div>', unsafe_allow_html=True)
