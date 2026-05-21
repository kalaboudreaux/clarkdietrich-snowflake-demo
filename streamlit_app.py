import streamlit as st
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from utils.styles import apply_custom_css, wow_metric

st.set_page_config(
    page_title="ClarkDietrich × Snowflake",
    page_icon="❄️",
    layout="wide",
    initial_sidebar_state="expanded"
)
apply_custom_css()

st.markdown("""
<div style="text-align: center; padding: 40px 0 20px 0;">
    <h1 style="font-size: 3rem; color: #11567F; margin-bottom: 0;">
        ❄️ ClarkDietrich × Snowflake
    </h1>
    <p style="font-size: 1.4rem; color: #666; margin-top: 5px;">
        Your Unified Data Platform for Steel Manufacturing Intelligence
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

col1, col2, col3, col4, col5, col6 = st.columns(6)
with col1:
    wow_metric("$4.2M", "Revenue Uplift")
with col2:
    wow_metric("135×", "Faster Quotes")
with col3:
    wow_metric("+22%", "Forecast Accuracy")
with col4:
    wow_metric("-18%", "Logistics Costs")
with col5:
    wow_metric("< 2 sec", "AI Insights")
with col6:
    wow_metric("1", "Unified Platform")

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(135deg, #f0f8ff 0%, #e8f4f8 100%); border-radius: 16px; padding: 30px; margin: 20px 0;">
    <h2 style="color: #11567F; margin-top: 0;">🎯 What You'll Experience</h2>
    <p style="color: #444; font-size: 1.1rem;">
        This interactive demo showcases how Snowflake solves ClarkDietrich's specific use cases — 
        from AI-powered pricing to natural language data access. Every feature shown here is 
        <strong>production-ready on Snowflake today</strong>.
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

col_a, col_b, col_c = st.columns(3)

with col_a:
    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">💰 Pricing Optimization</h3>
        <p style="color: #555;">AI-driven pricing using historical data, market signals & predictive analytics. Generate optimized quotes instantly.</p>
        <p style="color: #29B5E8; font-weight: 600;">Case Study: JELD-WEN — €10M incremental revenue</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">🚛 Route Optimization</h3>
        <p style="color: #555;">Real-time fleet telematics, geospatial analytics, and delivery route optimization with interactive maps.</p>
        <p style="color: #29B5E8; font-weight: 600;">Case Study: Ryder — $6.2M revenue influence</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

with col_b:
    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">⚡ Quote Automation</h3>
        <p style="color: #555;">Replace Endeavor with instant AI-powered quoting. Multi-product quotes in under 2 seconds.</p>
        <p style="color: #29B5E8; font-weight: 600;">Case Study: WM — 10 second quotes (was 1 min)</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">🏪 Marketplace Data</h3>
        <p style="color: #555;">5,000+ live data sets — S&P Global steel pricing, DAT freight rates, weather data. Zero ETL required.</p>
        <p style="color: #29B5E8; font-weight: 600;">+22% forecast accuracy with external signals</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

with col_c:
    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">📷 Unstructured Data</h3>
        <p style="color: #555;">IR cameras + Cortex AI for automated steel classification and "Tetris" skid packing optimization.</p>
        <p style="color: #29B5E8; font-weight: 600;">Case Study: BASE Automation — -20% downtime</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown("""
    <div style="background: white; border: 1px solid #e0e0e0; border-radius: 12px; padding: 24px; height: 280px; box-shadow: 0 2px 8px rgba(0,0,0,0.06);">
        <h3 style="color: #11567F;">🤖 AI Natural Language</h3>
        <p style="color: #555;">Ask questions in plain English — Cortex Agents generate SQL, fetch results, and deliver insights instantly.</p>
        <p style="color: #29B5E8; font-weight: 600;">No SQL knowledge needed. Full data access.</p>
        <p style="font-size: 0.85rem; color: #888;">👈 Navigate via sidebar</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

st.markdown("""
<div style="text-align: center; padding: 20px;">
    <h2 style="color: #11567F;">🏆 Customer Success Stories</h2>
</div>
""", unsafe_allow_html=True)

cs1, cs2, cs3 = st.columns(3)
with cs1:
    st.markdown("""
    <div class="case-study-card">
        <h4 style="color: #11567F;">JELD-WEN</h4>
        <p style="font-size: 2rem; color: #29B5E8; font-weight: 700; margin: 5px 0;">€10M</p>
        <p style="color: #555;">Incremental revenue from transforming pricing strategy. Consolidated 35+ systems into a single source of truth.</p>
    </div>
    """, unsafe_allow_html=True)
with cs2:
    st.markdown("""
    <div class="case-study-card">
        <h4 style="color: #11567F;">ABB</h4>
        <p style="font-size: 2rem; color: #29B5E8; font-weight: 700; margin: 5px 0;">$900M</p>
        <p style="color: #555;">Revenue growth influenced by data-driven pricing optimization. Unified 40 ERPs on Snowflake.</p>
    </div>
    """, unsafe_allow_html=True)
with cs3:
    st.markdown("""
    <div class="case-study-card">
        <h4 style="color: #11567F;">Ryder</h4>
        <p style="font-size: 2rem; color: #29B5E8; font-weight: 700; margin: 5px 0;">$6.2M</p>
        <p style="color: #555;">Total revenue influence from data-driven logistics insights. Centralized all operational data including fleet management.</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

st.markdown("""
<div style="background: linear-gradient(135deg, #11567F 0%, #29B5E8 100%); border-radius: 16px; padding: 30px; text-align: center; color: white;">
    <h2 style="color: white; margin-top: 0;">Ready to Get Started?</h2>
    <p style="font-size: 1.1rem; color: #e0f0f8;">
        Snowflake consolidates ERP, CRM, IoT, and market data into one platform.<br>
        Cortex AI adds intelligence — no separate ML infrastructure needed.
    </p>
    <p style="font-size: 1.3rem; font-weight: 600; color: white; margin-top: 15px;">
        👈 Explore each use case in the sidebar
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.caption("Demo built with Streamlit + Snowflake | Synthetic data for demonstration purposes | © 2026 Snowflake Inc.")
