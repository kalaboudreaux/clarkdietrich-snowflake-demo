import streamlit as st


def apply_custom_css():
    st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #11567F;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        margin-top: 0;
    }
    .metric-card {
        background: linear-gradient(135deg, #f0f8ff 0%, #e8f4f8 100%);
        border-radius: 12px;
        padding: 20px;
        border-left: 4px solid #29B5E8;
        margin-bottom: 10px;
    }
    .metric-value {
        font-size: 2rem;
        font-weight: 700;
        color: #11567F;
    }
    .metric-label {
        font-size: 0.9rem;
        color: #666;
    }
    .wow-metric {
        background: linear-gradient(135deg, #29B5E8 0%, #11567F 100%);
        border-radius: 12px;
        padding: 24px;
        color: white;
        text-align: center;
    }
    .wow-metric h2 {
        color: white;
        margin: 0;
        font-size: 2.5rem;
    }
    .wow-metric p {
        color: #e0f0f8;
        margin: 5px 0 0 0;
    }
    .case-study-card {
        background: white;
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        padding: 16px;
        margin-bottom: 12px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    .speed-comparison {
        display: flex;
        align-items: center;
        gap: 20px;
    }
    .timer-display {
        font-size: 3rem;
        font-weight: 700;
        color: #29B5E8;
        text-align: center;
    }
    .section-divider {
        border-top: 2px solid #29B5E8;
        margin: 30px 0;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
    }
    </style>
    """, unsafe_allow_html=True)


def page_header(title, subtitle=""):
    st.markdown(f'<p class="main-header">{title}</p>', unsafe_allow_html=True)
    if subtitle:
        st.markdown(f'<p class="sub-header">{subtitle}</p>', unsafe_allow_html=True)
    st.markdown('<div class="section-divider"></div>', unsafe_allow_html=True)


def metric_card(label, value, delta=None):
    delta_html = f'<span style="color: #00a67d; font-size: 0.85rem;">▲ {delta}</span>' if delta else ''
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-value">{value} {delta_html}</div>
        <div class="metric-label">{label}</div>
    </div>
    """, unsafe_allow_html=True)


def wow_metric(value, label):
    st.markdown(f"""
    <div class="wow-metric">
        <h2>{value}</h2>
        <p>{label}</p>
    </div>
    """, unsafe_allow_html=True)
