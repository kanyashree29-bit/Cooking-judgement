import streamlit as st
import random
import json
import base64

# ─── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MasterChef Judge AI",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Inter:wght@400;500;600&display=swap');

/* Main Background and Colors */
html, body, .stApp {
    background-color: #ffffff;
    color: #1a1a1a;
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background-color: #f8f9fa;
    border-right: 1px solid #eaeaea;
}

/* Headers */
h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #1a1a1a !important;
    font-weight: 700 !important;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
    background: transparent;
    padding-bottom: 0px;
    border-bottom: 1px solid #ddd;
}
.stTabs [data-baseweb="tab"] {
    color: #666;
    font-weight: 600;
    font-size: 0.95rem;
    padding: 10px 15px;
    background: #f0f0f0;
    border-radius: 6px 6px 0 0;
    border: 1px solid transparent;
}
.stTabs [aria-selected="true"] {
    background-color: #ff8c00 !important;
    color: white !important;
    box-shadow: none !important;
}

/* Serve Button */
.serve-btn > button {
    background: linear-gradient(90deg, #ff8c00, #ff9d2e) !important;
    color: white !important;
    border: none !important;
    font-weight: 600 !important;
    letter-spacing: 1px !important;
    padding: 0.8rem !important;
    border-radius: 8px !important;
    width: 100% !important;
    transition: transform 0.1s ease !important;
}
.serve-btn > button:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 4px 12px rgba(255,140,0,0.3) !important;
}

/* Labels */
label {
    font-size: 0.75rem !important;
    text-transform: uppercase !important;
    color: #666 !important;
    letter-spacing: 0.5px !important;
    font-weight: 600 !important;
}

/* Inputs */
.stTextInput input, .stTextArea textarea {
    border: 1px solid #ddd !important;
    border-radius: 6px !important;
    background: white !important;
    color: #333 !important;
    padding: 10px !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
    border-color: #ff8c00 !important;
    box-shadow: 0 0 0 1px #ff8c00 !important;
}

/* Verdict Box */
.verdict-box {
    border: 1px solid #ffcc80;
    border-left: 5px solid #ff8c00;
    background-color: #fffaf0;
    border-radius: 8px;
    padding: 1.5rem;
    margin-top: 1rem;
    color: #333;
    box-shadow: 0 2px 8px rgba(0,0,0,0.02);
}
.verdict-title {
    font-weight: 600;
    color: #666;
    font-size: 0.85rem;
    letter-spacing: 1px;
    margin-bottom: 0.5rem;
}
.verdict-scores {
    margin-top: 0.5rem;
}
.score-line {
    margin-bottom: 0.8rem;
    line-height: 1.6;
}
.score-value {
    font-weight: 600;
    color: #1a1a1a;
}
</style>
""", unsafe_allow_html=True)

# ─── Data & Helpers ────────────────────────────────────────────────────────────

if "verdicts" not in st.session_state:
    st.session_state.verdicts = []

def encode_image(uploaded_file):
    return base64.b64encode(uploaded_file.getvalue()).decode('utf-8')

import time

def evaluate_dish_groq(dish_name, description, uploaded_image=None):
    time.sleep(2) # Simulate processing
    return {
        "presentation": "8/10 — The visual appeal is quite striking, displaying an elegant balance of colors. The plating is neat, although there's room for a bit more dynamic contrast to further elevate the presentation.",
        "taste": "9/10 — The flavor profile promises to be perfectly balanced, offering a rich and inviting taste. The described textures seem well thought out, ensuring each bite remains engaging.",
        "creativity": "7/10 — A classic approach with a solid foundation. While it may not push the boundaries of culinary innovation, the harmony of the traditional ingredients is commendable.",
        "technique": "8/10 — The cooking methods described point to a strong grasp of fundamentals. Execution appears precise, reflecting a reassuring level of culinary skill and attention to detail.",
        "overall_thoughts": "This is a robust and highly enjoyable dish, Chef! You've successfully navigated the balance of classic flavors. My final verdict: execution is strong, but take bigger risks next time! 💥"
    }

# ─── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Configuration")
    
    st.markdown("---")
    st.markdown("### 📖 How to Use")
    st.markdown("**Judge My Dish**")
    st.markdown("1. Enter your dish name\n2. Describe ingredients & method\n3. Optionally upload a photo\n4. Click Serve to Judge")
    
    st.markdown("<br>**Mystery Box**", unsafe_allow_html=True)
    st.markdown("- Click Reveal Mystery Box to get a random cooking challenge!")

# ─── Main Content ─────────────────────────────────────────────────────────────

tab1, tab2, tab3 = st.tabs(["🔍 Judge My Dish", "🎁 Mystery Box Challenge", "📜 Past History"])

with tab1:
    col_left, space, col_right = st.columns([1.2, 0.1, 1.2])
    
    with col_left:
        st.markdown("<h2>Present Your Dish</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color:#666; font-size:0.9rem; margin-top:-10px; margin-bottom:20px;'>Describe your dish in detail. The judge misses nothing.</p>", unsafe_allow_html=True)
        
        dish_name = st.text_input("DISH NAME", placeholder="e.g., pulav")
        dish_desc = st.text_area("DISH DESCRIPTION", height=150, placeholder="e.g., everyday meals. The dish is made by sautéing whole spices...")
        
        st.markdown("<label style='font-size: 0.75rem;'>UPLOAD A PHOTO (OPTIONAL — FOR VISUAL JUDGING)</label>", unsafe_allow_html=True)
        uploaded_image = st.file_uploader("", type=["jpg", "jpeg", "png"], label_visibility="collapsed")
        
        if uploaded_image:
            st.image(uploaded_image, use_container_width=True, caption=uploaded_image.name)

    with col_right:
        st.markdown("<h2>Chef Maximus's Verdict</h2>", unsafe_allow_html=True)
        st.markdown("<p style='color:#666; font-size:0.9rem; margin-top:-10px; margin-bottom:20px;'>Submit your dish and await judgment.</p>", unsafe_allow_html=True)
        
        st.markdown('<div class="serve-btn">', unsafe_allow_html=True)
        serve_clicked = st.button("🔥 SERVE TO JUDGE")
        st.markdown('</div>', unsafe_allow_html=True)
        
        if serve_clicked:
            if not dish_name or not dish_desc:
                st.error("You cannot present an empty plate. Give the dish a name and description.")
            else:
                with st.spinner("Chef Maximus is tasting..."):
                    verdict = evaluate_dish_groq(dish_name, dish_desc, uploaded_image)
                    
                    if "error" in verdict:
                        st.error(f"Judging failed: {verdict['error']}")
                    else:
                        st.session_state.verdicts.append({"name": dish_name, "verdict": verdict})
        
        # Display the latest verdict for this dish
        if st.session_state.verdicts:
            latest = st.session_state.verdicts[-1]
            v = latest["verdict"]
            st.markdown(f"""
<div class="verdict-box">
<div class="verdict-title">🍽️ DISH EVALUATION</div>
<div style="font-weight:500; margin-bottom:1rem;">Dish Name: {latest['name']}</div>

<div class="verdict-title">📊 SCORES:</div>
<div class="verdict-scores">
<div class="score-line">• <b>Presentation:</b> {v.get('presentation', 'N/A')}</div>
<div class="score-line">• <b>Taste:</b> {v.get('taste', 'N/A')}</div>
<div class="score-line">• <b>Creativity:</b> {v.get('creativity', 'N/A')}</div>
<div class="score-line">• <b>Technique:</b> {v.get('technique', 'N/A')}</div>
</div>

<hr style="border-color:#ffcc80; margin:1.5rem 0;">
<div style="font-style:italic;">"{v.get('overall_thoughts', '')}"</div>
</div>
            """, unsafe_allow_html=True)

with tab2:
    st.markdown("<h2>Mystery Box Challenge</h2>", unsafe_allow_html=True)
    st.write("Click below to reveal ingredients you must use.")
    if st.button("🎁 Reveal Mystery Box"):
        ingredients = ["Dragon fruit", "Coconut milk", "Smoked Paprika", "Tofu", "Cashews"]
        random.shuffle(ingredients)
        st.success(f"Your ingredients: **{', '.join(ingredients[:4])}**")
        st.info("Rule: You must make a savory dish with these.")

with tab3:
    st.markdown("<h2>Past History</h2>", unsafe_allow_html=True)
    if not st.session_state.verdicts:
        st.write("No dishes judged yet.")
    else:
        for idx, item in enumerate(reversed(st.session_state.verdicts)):
            st.markdown(f"**Dish:** {item['name']}")
            st.write(item['verdict'].get('overall_thoughts', ''))
            st.markdown("---")