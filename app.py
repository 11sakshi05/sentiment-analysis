import streamlit as st
import joblib
from src.preprocessing import clean_text

# 1. Page Configuration
st.set_page_config(
    page_title="Sentiment Intelligence AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Custom CSS Injection for Modern UI/UX
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }

    /* Main Container Padding */
    .main .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1100px;
    }

    /* Hero Banner Styling */
    .hero-container {
        background: linear-gradient(135deg, #1e3a8a 0%, #3b82f6 100%);
        padding: 2.5rem 2rem;
        border-radius: 16px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 25px -5px rgba(59, 130, 246, 0.3);
    }
    
    .hero-title {
        font-size: 2.4rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        letter-spacing: -0.02em;
    }
    
    .hero-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
        font-weight: 300;
    }

    /* Card Styling */
    .custom-card {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        border-radius: 12px;
        padding: 1.5rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        margin-bottom: 1.5rem;
    }

    /* Output Alert Boxes */
    .result-box-pos {
        background-color: #f0fdf4;
        border-left: 6px solid #22c55e;
        padding: 1.25rem;
        border-radius: 8px;
        color: #14532d;
    }

    .result-box-neg {
        background-color: #fef2f2;
        border-left: 6px solid #ef4444;
        padding: 1.25rem;
        border-radius: 8px;
        color: #7f1d1d;
    }

    /* Streamlit Button Tweaks */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: white;
        border-radius: 8px;
        font-weight: 600;
        font-size: 1rem;
        padding: 0.6rem 1rem;
        border: none;
        transition: all 0.3s ease;
    }

    div.stButton > button:hover {
        background: linear-gradient(135deg, #1d4ed8 0%, #1e40af 100%);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.3);
        transform: translateY(-1px);
    }
</style>
""", unsafe_allow_html=True)

# 3. Load Model Artifacts (Cached)
@st.cache_resource
def load_artifacts():
    vectorizer = joblib.load('models/tfidf_vectorizer.pkl')
    model = joblib.load('models/sentiment_model.pkl')
    return vectorizer, model

try:
    vectorizer, model = load_artifacts()
except Exception:
    st.error("⚠️ Model artifacts missing! Ensure `models/tfidf_vectorizer.pkl` and `models/sentiment_model.pkl` exist.")
    st.stop()

# 4. Sidebar Controls & Information
with st.sidebar:
    st.image("https://img.icons8.com/isometric/100/brain.png", width=70)
    st.title("Project Controls")
    st.markdown("---")
    
    st.subheader("💡 Sample Test Cases")
    sample_selected = st.selectbox(
        "Load preset review:",
        [
            "Select or Type Custom Below...",
            "🌟 Outstanding performance! The direction and soundtrack were phenomenal.",
            "❌ Terrible experience. Waste of time and money, totally disappointed.",
            "🤔 It started well, but the second half dragged on severely."
        ]
    )
    
    st.markdown("---")
    st.markdown("**Model Details:**")
    st.caption("• **Algorithm:** Logistic Regression")
    st.caption("• **Vectorization:** TF-IDF (N-grams)")
    st.caption("• **Dataset:** IMDB 50K Dataset")

# 5. Main Layout Header
st.markdown("""
<div class="hero-container">
    <div class="hero-title">✨ Sentiment Intelligence Platform</div>
    <div class="hero-subtitle">Real-time Natural Language Processing & Sentiment Classification</div>
</div>
""", unsafe_allow_html=True)

# 6. Input Layout
col_input, col_info = st.columns([2, 1], gap="medium")

with col_input:
    st.subheader("🔍 Review Input")
    
    # Set text area default based on sidebar dropdown selection
    default_text = "" if sample_selected.startswith("Select") else sample_selected
    
    user_input = st.text_area(
        "Enter product or movie review text below:",
        value=default_text,
        height=180,
        placeholder="e.g., 'The product quality exceeded my expectations! Highly recommended.'"
    )
    
    analyze_btn = st.button("🚀 Analyze Sentiment", type="primary")

with col_info:
    st.subheader("📌 Quick Tips")
    st.info(
        "**How to get high accuracy:**\n"
        "- Enter complete sentences.\n"
        "- Works best with movie, product, or customer feedback text.\n"
        "- Displays real-time probability confidence scoring."
    )

# 7. Prediction Logic and Output Rendering
if analyze_btn:
    if not user_input.strip():
        st.warning("⚠️ Please enter some text before analyzing.")
    else:
        with st.spinner("Processing natural language features..."):
            # Clean and Vectorize
            cleaned_text = clean_text(user_input)
            vectorized_input = vectorizer.transform([cleaned_text])
            
            # Inference
            prediction = model.predict(vectorized_input)[0]
            probabilities = model.predict_proba(vectorized_input)[0]
            
            pos_prob = probabilities[1] * 100
            neg_prob = probabilities[0] * 100
            confidence = probabilities[prediction] * 100

        st.markdown("---")
        st.subheader("📊 Analysis Results")
        
        res_col1, res_col2 = st.columns([1.5, 1], gap="medium")
        
        with res_col1:
            if prediction == 1:
                st.markdown(f"""
                <div class="result-box-pos">
                    <h3 style="margin:0; color:#15803d;">😊 Sentiment: POSITIVE</h3>
                    <p style="margin:5px 0 0 0; font-size:0.95rem;">The input review conveys positive feedback and satisfaction.</p>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="result-box-neg">
                    <h3 style="margin:0; color:#b91c1c;">😠 Sentiment: NEGATIVE</h3>
                    <p style="margin:5px 0 0 0; font-size:0.95rem;">The input review conveys critical or negative sentiment.</p>
                </div>
                """, unsafe_allow_html=True)

        with res_col2:
            st.metric(label="Model Confidence Score", value=f"{confidence:.2f}%")

        # Probability Distribution Progress Bars
        st.markdown("<br>", unsafe_allow_html=True)
        st.write("### 📈 Probability Breakdown")
        
        p_col1, p_col2 = st.columns(2)
        with p_col1:
            st.write(f"**Positive Sentiment:** `{pos_prob:.2f}%`")
            st.progress(int(pos_prob) / 100)
        with p_col2:
            st.write(f"**Negative Sentiment:** `{neg_prob:.2f}%`")
            st.progress(int(neg_prob) / 100)