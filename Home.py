import streamlit as st

st.set_page_config(
    page_title="Gurgaon Real Estate App",
    page_icon="🏠",
    layout="wide"
)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div style='padding: 0.5rem 0 0.25rem'>
    <span style='font-size:13px; color:gray'>📍 Gurgaon, India</span><br>
    <span style='font-size:26px; font-weight:700'>🏠 Real Estate Price Prediction & Analytics</span><br>
    <span style='font-size:13px; color:gray'>An end-to-end ML app to predict prices, explore trends, discover listings, and uncover sector insights.</span>
</div>
""", unsafe_allow_html=True)

st.divider()

# ── Feature cards ─────────────────────────────────────────────────────────────
col1, col2, col3, col4 = st.columns(4)

with col1:
    with st.container(border=True):
        st.markdown("**📈 Price Predictor**")
        st.caption("ML-powered estimate using Random Forest with feature engineering.")
        st.page_link("pages/1_PricePredictor.py", label="Open →")

with col2:
    with st.container(border=True):
        st.markdown("**🔍 Recommender**")
        st.caption("Find similar properties by amenities, location & budget.")
        st.page_link("pages/3_RecommendAppartments.py", label="Open →")

with col3:
    with st.container(border=True):
        st.markdown("**📊 Analytics**")
        st.caption("Heatmaps, distributions, word clouds & geo price patterns.")
        st.page_link("pages/2_AnalysisApp.py", label="Open →")

with col4:
    with st.container(border=True):
        st.markdown("**💡 Insights**")
        st.caption("Sector-wise comparisons, price jumps & sector rankings.")
        st.page_link("pages/4_Insights.py", label="Open →")

st.divider()

# ── Stats row ─────────────────────────────────────────────────────────────────
c1, c2, c3, c4 = st.columns(4)
c1.metric("Model", "Random Forest")
c2.metric("Data", "Flats & Houses")
c3.metric("Modules", "4")
c4.metric("Deployed on", "Render")

st.divider()

# ── Footer ────────────────────────────────────────────────────────────────────
st.caption(
    "🛠️ `Python 3.12` · `Streamlit 1.46` · `Scikit-learn 1.7` · `Plotly 6.2` · `Pandas 2.3` · `Seaborn 0.13`  |  "
    "🔗 [real-estate-app.onrender.com](https://real-estate-app.onrender.com)"
)

st.sidebar.success("👆 Select a page above to get started")