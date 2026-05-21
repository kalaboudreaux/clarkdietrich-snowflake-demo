import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric
from utils.data_generator import generate_pricing_data

st.set_page_config(page_title="Pricing Optimization | ClarkDietrich", page_icon="📈", layout="wide")
apply_custom_css()
page_header("💰 Pricing Optimization Engine", "AI-driven pricing using historical data, market signals & predictive analytics")

df = generate_pricing_data(24)

col1, col2, col3, col4 = st.columns(4)
with col1:
    margin_improvement = 8.3
    wow_metric(f"+{margin_improvement}%", "Margin Improvement")
with col2:
    wow_metric("10 sec", "Quote Generation")
with col3:
    wow_metric("$2.4M", "Annual Revenue Uplift")
with col4:
    wow_metric("35+", "Data Sources Unified")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📊 Market Trends", "🤖 AI Price Optimizer", "📋 Generate Optimized Quote"])

with tab1:
    st.subheader("Steel Commodity Price Trends")
    selected_products = st.multiselect(
        "Select Products",
        df['product'].unique().tolist(),
        default=df['product'].unique().tolist()
    )
    filtered = df[df['product'].isin(selected_products)]
    fig = px.line(
        filtered, x='date', y='market_price', color='product',
        title='Market Price Trends ($/ton)',
        labels={'market_price': 'Price ($/ton)', 'date': ''},
        color_discrete_sequence=['#29B5E8', '#11567F', '#FF6B35']
    )
    fig.update_layout(
        hovermode='x unified',
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#11567F'),
        height=400
    )
    fig.update_xaxes(gridcolor='#f0f0f0')
    fig.update_yaxes(gridcolor='#f0f0f0')
    st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        fig2 = px.bar(
            filtered.groupby('product')['volume_tons'].sum().reset_index(),
            x='product', y='volume_tons',
            title='Volume by Product (tons)',
            color='product',
            color_discrete_sequence=['#29B5E8', '#11567F', '#FF6B35']
        )
        fig2.update_layout(showlegend=False, height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig2, use_container_width=True)
    with c2:
        vol_over_time = filtered.groupby(['date', 'product'])['volume_tons'].sum().reset_index()
        fig3 = px.area(
            vol_over_time, x='date', y='volume_tons', color='product',
            title='Volume Trend Over Time',
            color_discrete_sequence=['#29B5E8', '#11567F', '#FF6B35']
        )
        fig3.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig3, use_container_width=True)

with tab2:
    st.subheader("Real-Time Price Optimization Simulator")
    st.info("💡 Adjust market conditions below and watch the AI-optimized price recommendation update in real-time.")

    col_a, col_b = st.columns([1, 2])
    with col_a:
        st.markdown("**Market Conditions**")
        raw_material_change = st.slider("Raw Material Cost Change (%)", -20, 20, 0, key="raw")
        demand_index = st.slider("Demand Index", 50, 150, 100, key="demand")
        competitor_pressure = st.slider("Competitor Pressure", 1, 10, 5, key="comp")
        seasonality = st.select_slider("Season", options=["Q1 (Low)", "Q2 (Rising)", "Q3 (Peak)", "Q4 (Declining)"], value="Q2 (Rising)")

        season_factor = {"Q1 (Low)": 0.92, "Q2 (Rising)": 1.0, "Q3 (Peak)": 1.08, "Q4 (Declining)": 0.96}[seasonality]

    with col_b:
        base = 1050
        market_adjusted = base * (1 + raw_material_change / 100) * season_factor
        demand_factor = demand_index / 100
        comp_factor = 1 - (competitor_pressure - 5) * 0.01
        ai_price = market_adjusted * demand_factor * comp_factor * 1.05
        static_price = base * 1.03

        fig_compare = go.Figure()
        categories = ['Static Pricing<br>(Legacy)', 'Market-Adjusted<br>(Basic)', 'AI-Optimized<br>(Snowflake Cortex)']
        values = [static_price, market_adjusted, ai_price]
        colors = ['#cccccc', '#FFB347', '#29B5E8']
        fig_compare.add_trace(go.Bar(
            x=categories, y=values,
            marker_color=colors,
            text=[f'${v:,.0f}' for v in values],
            textposition='outside',
            textfont=dict(size=16, color='#11567F')
        ))
        margin_gain = ((ai_price - static_price) / static_price) * 100
        fig_compare.update_layout(
            title=f'Price Recommendation Comparison | AI Margin Gain: +{margin_gain:.1f}%',
            yaxis_title='Price ($/ton)',
            height=400,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            showlegend=False
        )
        fig_compare.update_yaxes(gridcolor='#f0f0f0')
        st.plotly_chart(fig_compare, use_container_width=True)

        mc1, mc2, mc3 = st.columns(3)
        mc1.metric("Static Price", f"${static_price:,.0f}/ton")
        mc2.metric("Market-Adjusted", f"${market_adjusted:,.0f}/ton", f"{((market_adjusted-static_price)/static_price)*100:+.1f}%")
        mc3.metric("AI-Optimized", f"${ai_price:,.0f}/ton", f"{margin_gain:+.1f}%")

with tab3:
    st.subheader("Instant AI-Powered Quote Generation")

    qc1, qc2, qc3 = st.columns(3)
    with qc1:
        product_sel = st.selectbox("Product", ["Hot Rolled Coil", "Cold Rolled", "Galvanized"])
    with qc2:
        quantity = st.number_input("Quantity (tons)", min_value=10, max_value=10000, value=500, step=50)
    with qc3:
        region = st.selectbox("Delivery Region", ["Midwest", "Northeast", "Southeast", "West"])

    if st.button("⚡ Generate Optimized Quote", type="primary", use_container_width=True):
        import time
        with st.spinner("Analyzing market conditions..."):
            time.sleep(0.5)
        with st.spinner("Running pricing model..."):
            time.sleep(0.3)
        with st.spinner("Optimizing margins..."):
            time.sleep(0.2)

        base_prices = {'Hot Rolled Coil': 820, 'Cold Rolled': 1080, 'Galvanized': 1230}
        region_mult = {'Midwest': 1.0, 'Northeast': 1.04, 'Southeast': 1.02, 'West': 1.06}
        base = base_prices[product_sel]
        price = base * region_mult[region]
        discount = min(quantity / 10000 * 5, 4.5)
        final_price = price * (1 - discount / 100)

        st.success("✅ Quote generated in **1.2 seconds** (Legacy system average: **4.5 minutes**)")

        st.markdown("---")
        r1, r2 = st.columns([2, 1])
        with r1:
            st.markdown(f"""
            ### 📄 Quote #QT-{np.random.randint(10000, 99999)}
            | Field | Value |
            |-------|-------|
            | **Customer** | Sample Construction Co. |
            | **Product** | {product_sel} |
            | **Quantity** | {quantity:,} tons |
            | **Region** | {region} |
            | **Base Price** | ${price:,.2f}/ton |
            | **Volume Discount** | {discount:.1f}% |
            | **Final Price** | **${final_price:,.2f}/ton** |
            | **Total** | **${final_price * quantity:,.0f}** |
            | **Valid Until** | {(pd.Timestamp.now() + pd.Timedelta(days=7)).strftime('%B %d, %Y')} |
            """)
        with r2:
            st.markdown("**Pricing Intelligence**")
            st.metric("Market Position", "Competitive", "+2.3%")
            st.metric("Win Probability", "78%", "+12%")
            st.metric("Margin", f"{np.random.uniform(14, 19):.1f}%", "+3.1%")
