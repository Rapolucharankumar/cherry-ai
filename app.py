import streamlit as st
import json
import PyPDF2
import requests
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import matplotlib.pyplot as plt

# 🌿 CHERRY AI - LIGHT & AIRY FARM MINERALS THEME (Clear Text & Emojis)

st.set_page_config(
    page_title="CherryAI Career OS", 
    layout="wide", 
    initial_sidebar_state="collapsed",
)

# Advanced CSS for Fluid Animations, Organic Shapes, and Glassmorphism
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Playfair+Display:ital,wght@0,400;0,500;0,600;1,400&display=swap');

    /* 1. Fluid Animated Background (Mild Blue Theme) */
    .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
        background: linear-gradient(-45deg, #e6f0fa, #dbeafe, #eff6ff, #f0f7ff) !important;
        background-color: #e6f0fa !important;
        background-size: 400% 400%;
        animation: liquidGradient 18s ease infinite;
        font-family: 'Outfit', sans-serif !important;
        overflow-x: hidden;
    }
    
    /* Ensure ALL Streamlit default text wrappers are forced to nice dark gray */
    .stApp > header, .stApp > div, .stMarkdown, p, span, div, h1, h2, h3, h4, h5, h6 {
        color: #2D3748 !important; 
    }

    @keyframes liquidGradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* 2. Organic Floating Blobs (Pastel Blues) */
    .stApp::before, .stApp::after {
        content: '';
        position: fixed;
        width: 60vw;
        height: 60vw;
        border-radius: 40% 60% 70% 30% / 40% 50% 60% 50%;
        animation: morph 20s ease-in-out infinite both alternate;
        z-index: -1;
        opacity: 0.5; /* Slightly more visible for the blue theme */
        filter: blur(90px); 
    }
    
    .stApp::before {
        background: #bfdbfe; /* Soft solid blue */
        top: -10vw;
        left: -10vw;
        animation-delay: 0s;
    }
    
    .stApp::after {
        background: #93c5fd; /* Soft medium blue */
        bottom: -20vw;
        right: -10vw;
        animation-duration: 25s;
        animation-delay: -5s;
    }
    
    /* Adds a third blob for extra smoothness */
    .block-container::before {
        content: '';
        position: fixed;
        width: 40vw;
        height: 40vw;
        border-radius: 50% 50% 30% 70% / 50% 50% 70% 50%;
        background: #e0e7ff; /* Soft indigo-blue */
        top: 30vh;
        left: 30vw;
        animation: morph 15s ease-in-out infinite both alternate-reverse;
        z-index: -1;
        opacity: 0.4;
        filter: blur(80px);
    }

    @keyframes morph {
        0%   { border-radius: 40% 60% 70% 30% / 40% 50% 60% 50%; transform: rotate(0deg) scale(1); }
        34%  { border-radius: 70% 30% 50% 50% / 30% 30% 70% 70%; transform: rotate(120deg) scale(1.05); }
        67%  { border-radius: 100% 60% 60% 100% / 100% 100% 60% 60%; transform: rotate(240deg) scale(0.95); }
        100% { border-radius: 40% 60% 70% 30% / 40% 50% 60% 50%; transform: rotate(360deg) scale(1); }
    }

    /* 3. Hide standard Streamlit header/footer */
    header { visibility: hidden; }
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    .stDeployButton { display: none; }
    
    /* 4. Main Container padding */
    .block-container {
        padding-top: 3rem !important;
        padding-bottom: 5rem !important;
        max-width: 1000px !important;
        z-index: 1;
    }

    /* 5. Typography */
    .hero-title {
        font-family: 'Playfair Display', serif;
        font-size: 5rem;
        font-weight: 500;
        color: #1a202c !important; /* Deep charcoal */
        line-height: 1.1;
        margin-bottom: 1rem;
        letter-spacing: -1.5px;
        animation: fadeInUp 1s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
        opacity: 0;
        transform: translateY(30px);
    }
    
    .hero-subtitle {
        font-family: 'Outfit', sans-serif;
        font-size: 1.35rem;
        color: #4a5568 !important; /* Medium dark gray */
        max-width: 600px;
        margin: 0 auto 3rem auto;
        font-weight: 400;
        line-height: 1.6;
        animation: fadeInUp 1s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
        animation-delay: 0.2s;
        opacity: 0;
        transform: translateY(30px);
    }

    /* 6. Glassmorphism Streamlit Inputs (Lighter Frosted Glass) */
    div[data-testid="stFileUploader"] {
        background: rgba(255, 255, 255, 0.85) !important;
        backdrop-filter: blur(25px) !important;
        -webkit-backdrop-filter: blur(25px) !important;
        border: 1px solid rgba(226, 232, 240, 0.9) !important;
        border-radius: 20px !important;
        padding: 2.5rem !important;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1);
        box-shadow: 0 10px 40px rgba(0,0,0,0.04);
    }
    
    div[data-testid="stFileUploader"]:hover {
        transform: translateY(-4px);
        box-shadow: 0 15px 50px rgba(0,0,0,0.08);
        background: rgba(255, 255, 255, 0.95) !important;
    }

    /* Force file uploader text to be dark */
    div[data-testid="stFileUploader"] * {
        color: #2D3748 !important;
    }
    
    .stTextInput > div > div > input, 
    .stSelectbox > div > div > div {
        background: rgba(255, 255, 255, 0.8) !important;
        backdrop-filter: blur(20px) !important;
        border: 1px solid rgba(226, 232, 240, 0.9) !important;
        border-radius: 12px !important;
        padding: 1.2rem !important;
        font-size: 1.05rem !important;
        color: #1a202c !important; /* Stark dark text */
        box-shadow: 0 4px 15px rgba(0,0,0,0.02) !important;
        transition: all 0.3s ease;
    }
    
    /* Input placeholder styling */
    .stTextInput > div > div > input::placeholder {
        color: #a0aec0 !important;
        font-weight: 400;
    }

    .stTextInput > div > div > input:focus,
    .stSelectbox > div > div > div:focus {
        background: #ffffff !important;
        border-color: #8FBC8F !important;
        box-shadow: 0 0 0 3px rgba(143, 188, 143, 0.3) !important;
    }
    
    /* VERY AGGRESSIVE OVERRIDE FOR ALL DROPDOWNS AND POPUPS */
    [data-baseweb="select"] > div,
    [data-baseweb="menu"],
    div[role="listbox"],
    ul[role="listbox"],
    ul[role="listbox"] > li {
        background-color: rgba(255, 255, 255, 0.98) !important;
        color: #1a202c !important;
    }
    
    div[role="listbox"] ul li div,
    ul[role="listbox"] li span,
    ul[role="listbox"] li div {
        color: #1a202c !important; 
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.05rem !important;
        background-color: transparent !important;
    }
    
    /* Dropdown hover state */
    ul[role="listbox"] li:hover,
    div[role="listbox"] ul li:hover {
        background-color: #f0fdf4 !important;
        color: #2F855A !important;
    }
    
    /* File uploader inner text (Drag and drop file here, etc.) */
    div[data-testid="stFileUploadDropzone"] div,
    div[data-testid="stFileUploadDropzone"] span,
    div[data-testid="stFileUploadDropzone"] p {
        color: #4a5568 !important;
    }

    /* 7. Beautiful Buttons */
    div.stButton > button {
        background: #38A169 !important; /* Bright, pleasant green */
        color: #ffffff !important; /* White text on button */
        border: none !important;
        border-radius: 12px !important;
        padding: 0.8rem 2.5rem !important;
        font-weight: 500 !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.1rem !important;
        letter-spacing: 0.5px !important;
        transition: all 0.4s cubic-bezier(0.165, 0.84, 0.44, 1) !important;
        box-shadow: 0 8px 25px rgba(56, 161, 105, 0.25) !important;
        width: 100%;
    }
    
    div.stButton > button:hover {
        transform: translateY(-3px) !important;
        box-shadow: 0 12px 30px rgba(56, 161, 105, 0.35) !important;
        background: #2F855A !important;
    }
    
    /* Ensure the button text stays white */
    div.stButton > button * {
        color: #ffffff !important;
    }

    /* 8. Glassmorphism Dashboard Cards */
    .metric-card {
        background: rgba(255, 255, 255, 0.85); /* Whiter background */
        backdrop-filter: blur(25px);
        -webkit-backdrop-filter: blur(25px);
        border-radius: 24px;
        padding: 2.5rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.04), inset 0 0 0 1px rgba(255,255,255,0.8);
        height: 100%;
        transition: transform 0.5s cubic-bezier(0.165, 0.84, 0.44, 1), background 0.5s ease;
        animation: fadeInUp 0.8s cubic-bezier(0.2, 0.8, 0.2, 1) forwards;
        opacity: 0;
        transform: translateY(30px);
        border: 1px solid rgba(226, 232, 240, 0.6);
    }
    
    .metric-card:hover {
        transform: translateY(-8px);
        background: rgba(255, 255, 255, 0.95);
        box-shadow: 0 20px 50px rgba(0,0,0,0.08), inset 0 0 0 1px rgba(255,255,255,1);
    }

    .card-title {
        font-size: 0.9rem;
        text-transform: uppercase;
        letter-spacing: 2px;
        color: #718096 !important;
        font-weight: 600;
        margin-bottom: 1rem;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    .card-value {
        font-family: 'Playfair Display', serif;
        font-size: 4.5rem;
        font-weight: 500;
        color: #2F855A !important; /* Nature green */
        line-height: 1;
        margin-bottom: 0.5rem;
    }

    /* 9. Skill Tags (Blue Theme) */
    .skill-tag {
        display: inline-block;
        background: #eff6ff;
        color: #1e40af !important; /* Deep blue text */
        padding: 8px 16px;
        border-radius: 30px;
        font-size: 0.95rem;
        margin: 0 8px 8px 0;
        border: 1px solid #bfdbfe;
        box-shadow: 0 2px 10px rgba(0,0,0,0.02);
        font-weight: 500;
    }
    
    .skill-tag.missing {
        background: #eff6ff;
        color: #2563eb !important; /* Brighter blue for missing instead of red */
        border-color: #93c5fd;
    }
    
    /* Standard Fade In Animation */
    @keyframes fadeInUp {
        to { opacity: 1; transform: translateY(0); }
    }
    
    .stMarkdown {
        z-index: 2; /* Keep text above blobs */
    }
    
    /* Make Streamlit native labels dark */
    label {
        color: #2D3748 !important;
        font-weight: 500 !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------
# DROPDOWN & BASEWEB HACK (Fixing the black dropdown)
# -----------------
st.markdown("""
<style>
    /* Direct override for the floating BaseWeb Select Popover */
    div[data-baseweb="popover"],
    div[data-baseweb="popover"] > div,
    div[data-baseweb="menu"],
    ul[role="listbox"],
    div[role="listbox"] {
        background-color: #000000 !important;
        border-radius: 12px !important;
        border: 1px solid rgba(0,0,0,0.05) !important;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1) !important;
    }
    
    /* Ensure the list items themselves are white with dark text */
    ul[role="listbox"] li,
    div[role="listbox"] ul li,
    li[role="option"] {
        background-color: transparent !important;
        color: #1a202c !important;
        font-family: 'Outfit', sans-serif !important;
        font-size: 1.05rem !important;
        padding-top: 10px !important;
        padding-bottom: 10px !important;
    }
    
    /* Ensure the text inside the spans/divs inside the list items is dark */
    ul[role="listbox"] li *, 
    li[role="option"] * {
        color: #1a202c !important;
    }
    
    /* Hover effects for the dropdown (Blue theme) */
    ul[role="listbox"] li:hover,
    li[role="option"]:hover,
    div[role="listbox"] ul li:hover {
        background-color: #eff6ff !important;
        color: #2563eb !important;
    }
    ul[role="listbox"] li:hover *,
    li[role="option"]:hover * {
        color: #2563eb !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------
# DATA LOADING
# -----------------
try:
    with open("data/roles.json", "r") as f:
        roles = json.load(f)
except FileNotFoundError:
    roles = {
        "AI Engineer": ["python", "machine learning", "deep learning", "nlp", "pytorch", "tensorflow", "statistics"],
        "Full Stack Developer": ["html", "css", "javascript", "react", "node", "mongodb", "api"],
        "Data Analyst": ["python", "sql", "excel", "power bi", "statistics", "data visualization"],
        "UI/UX Designer": ["figma", "sketch", "adobe xd", "wireframing", "prototyping", "user research", "usability testing", "ui", "ux", "design systems"]
    }

# -----------------
# BRAND HEADER
# -----------------
st.markdown("""
<div style='position: relative; z-index: 100; padding: 1rem 2rem; display: flex; align-items: center; border-bottom: 1px solid rgba(0,0,0,0.05); background: rgba(255,255,255,0.4); backdrop-filter: blur(10px);'>
    <span style='font-size: 1.5rem; margin-right: 10px;'>🍒</span>
    <span style='font-family: "Playfair Display", serif; font-size: 1.8rem; font-weight: 700; color: #1a202c; letter-spacing: -0.5px;'>Cherry</span>
    <span style='font-family: "Outfit", sans-serif; font-size: 1.8rem; font-weight: 300; color: #4a5568;'>AI</span>
</div>
""", unsafe_allow_html=True)

# -----------------
# HERO SECTION
# -----------------
st.markdown("""
<div style='text-align: center; padding: 4rem 0 3rem 0; z-index: 10; position: relative;'>
    <div style='font-size: 3rem; margin-bottom: 1rem;'>🍒✨</div>
    <div class="hero-title">Elevating Careers</div>
    <div class="hero-subtitle">Discover your professional alignment through intelligent, semantic analysis. An elegant overview of your true potential. 🌿</div>
</div>
""", unsafe_allow_html=True)

# -----------------
# INPUT SECTION (Glassmorphism layout)
# -----------------
col_in1, col_in2, col_in3 = st.columns([1, 2, 1])

with col_in2:
    st.markdown("<p style='text-align: center; font-family: Playfair Display; font-size: 1.8rem; margin-bottom: 1.5rem; color: #1a202c !important;'>Begin Analysis 📄</p>", unsafe_allow_html=True)
    
    uploaded_file = st.file_uploader("Upload your resume (PDF) 📎", type=["pdf"])
    
    st.markdown("<br>", unsafe_allow_html=True)
    selected_role = st.selectbox("Select Target Role 🎯", list(roles.keys()))
    
    st.markdown("<br>", unsafe_allow_html=True)
    github_username = st.text_input("GitHub Username 💻", placeholder="Enter GitHub Username...")
    
    st.markdown("<br>", unsafe_allow_html=True)
    analyze_btn = st.button("Generate Insights ✨")

# -----------------
# LOGIC & PROCESSING
# -----------------
resume_text = ""
if uploaded_file and analyze_btn:
    with st.spinner("Distilling insights... 🌱"):
        try:
            pdf_reader = PyPDF2.PdfReader(uploaded_file)
            for page in pdf_reader.pages:
                if page.extract_text():
                    resume_text += page.extract_text()
        except:
            st.error("Could not read PDF. Please try another file. 🚫")
            
        # Simulating processing for premium feel
        import time
        time.sleep(1.2)

# -----------------
# RESULTS DASHBOARD
# -----------------
if resume_text and analyze_btn:
    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center; margin-bottom: 3rem; animation: fadeInUp 1s forwards; opacity: 0;'>
        <h2 style='font-family: Playfair Display; font-size: 3.5rem; color: #1a202c !important;'>Intelligence Distilled 🍯</h2>
        <p style='color: #4a5568 !important; font-size: 1.25rem;'>Your alignment metrics, beautifully visualized.</p>
    </div>
    """, unsafe_allow_html=True)

    # Calculate Match
    role_text = " ".join(roles[selected_role])
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([resume_text, role_text])
    similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
    score = round(similarity * 100, 1)

    # Top Row Metrics
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown(f"""
        <div class="metric-card" style="animation-delay: 0.1s;">
            <div class="card-title">🎯 Alignment Score</div>
            <div class="card-value" style="color: #2563eb !important;">{score}%</div>
            <p style="color: #4a5568 !important; margin-top: 1rem; font-size: 1.1rem; line-height: 1.5;">Match precision for <strong>{selected_role}</strong> based on semantic contextual analysis.</p>
        </div>
        """, unsafe_allow_html=True)
        
    with col2:
        missing = []
        present = []
        for skill in roles[selected_role]:
            if skill.lower() not in resume_text.lower():
                missing.append(skill)
            else:
                present.append(skill)
        
        missing_html = "".join([f'<span class="skill-tag missing">📘 {s.title()}</span>' for s in missing])
        
        st.markdown(f"""
        <div class="metric-card" style="animation-delay: 0.2s;">
            <div class="card-title">🧩 Growth Areas</div>
            <p style="color: #4a5568 !important; margin-bottom: 1.5rem; font-size: 1.1rem;">Skills required for the role not found in your document:</p>
            <div>{missing_html if missing_html else '<span style="color: #3b82f6 !important; font-weight: 600; font-size: 1.2rem;">✨ Flawless Profile Match</span>'}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)
    
    # Second Row Metrics
    col3, col4 = st.columns(2)
    
    with col3:
        st.markdown(f"""
        <div class="metric-card" style="animation-delay: 0.3s; padding-bottom: 0;">
            <div class="card-title">📊 Skill Presence</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Transparent matplotlib chart inside Streamlit
        fig, ax = plt.subplots(figsize=(6, 4))
        fig.patch.set_alpha(0)
        ax.patch.set_alpha(0)
        
        present_values = []
        for skill in roles[selected_role]:
            present_values.append(1 if skill.lower() in resume_text.lower() else 0)
            
        # Sophisticated color palette (pleasant mild blue)
        bars = ax.bar(roles[selected_role], present_values, color='#93c5fd', edgecolor='none', width=0.6, alpha=0.9)
        
        # Clean chart aesthetics
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        ax.spines['bottom'].set_color('#cbd5e0')
        ax.tick_params(axis='x', colors='#2d3748', length=0, pad=12)
        ax.tick_params(axis='y', colors='none', length=0)
        ax.set_yticks([])
        
        plt.xticks(rotation=45, ha='right', fontname='sans-serif', fontsize=11, fontweight='bold')
        
        # Position chart visually inside the above card 
        st.markdown('<div style="margin-top: -180px; position: relative; z-index: 10; padding: 0 2rem;">', unsafe_allow_html=True)
        st.pyplot(fig, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with col4:
        if github_username:
            with st.spinner("Analyzing web topology... 🌐"):
                response = requests.get(f"https://api.github.com/users/{github_username}/repos")
                if response.status_code == 200:
                    repos = response.json()
                    
                    languages = {}
                    for repo in repos:
                        lang = repo["language"]
                        if lang:
                            languages[lang] = languages.get(lang, 0) + 1
                    
                    top_langs = sorted(languages.items(), key=lambda x: x[1], reverse=True)[:4]
                    top_langs_html = "".join([f'<div style="display: flex; justify-content: space-between; margin-bottom: 0.8rem; border-bottom: 1px solid rgba(0,0,0,0.05); padding-bottom: 0.8rem;"><span style="color: #4a5568 !important; font-size: 1.1rem;">{lang}</span><span style="font-weight: 700; color: #1a202c !important; font-size: 1.1rem;">{count}</span></div>' for lang, count in top_langs])
                    
                    st.markdown(f"""
                    <div class="metric-card" style="animation-delay: 0.4s;">
                        <div class="card-title">💻 Developer Footprint</div>
                        <div style="font-size: 3rem; font-family: 'Playfair Display', serif; color: #2563eb !important; margin-bottom: 2rem;">{len(repos)} Repositories</div>
                        {top_langs_html}
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="metric-card" style="animation-delay: 0.4s;">
                        <div class="card-title">💻 Developer Footprint</div>
                        <p style="color: #e53e3e !important; font-weight: 500;">Unable to locate profile: @{github_username} 🕵️‍♀️</p>
                    </div>
                    """, unsafe_allow_html=True)
        else:
            roadmap_html = ""
            for i, item in enumerate(missing):
                roadmap_html += f'<div style="display:flex; align-items:center; margin-bottom: 1.2rem;"><div style="background: #ffffff; color: #2563eb; min-width: 32px; height: 32px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; margin-right: 16px; box-shadow: 0 4px 10px rgba(59, 130, 246, 0.15);">{i+1}</div><div><p style="margin: 0; color: #1a202c !important; font-weight: 600; font-size: 1.1rem;">Master {item.title()}</p></div></div>'
                
            st.markdown(f"""
            <div class="metric-card" style="animation-delay: 0.4s;">
                <div class="card-title">🗺️ Priority Roadmap</div>
                <div style="margin-top: 1.5rem;">
                {roadmap_html if roadmap_html else '<p style="color: #3b82f6 !important; font-size: 1.2rem; font-weight: 500;">Blueprint complete. Ready for deployment. 🚀</p>'}
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br><br><br>", unsafe_allow_html=True)
    st.markdown("""
    <div style='text-align: center; color: #718096 !important; font-size: 0.95rem; margin-top: 2rem;'>
        &copy; 2026 CherryAI. Crafted with absolute precision. 🍒
    </div>
    """, unsafe_allow_html=True)
