import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric
from utils.data_generator import generate_marketplace_data

st.set_page_config(page_title="Marketplace Data | ClarkDietrich", page_icon="🏪", layout="wide")
apply_custom_css()
page_header("🏪 Snowflake Marketplace Data Enrichment", "5,000+ live data sets — no ETL, instant access")

col1, col2, col3, col4 = st.columns(4)
with col1:
    wow_metric("+22%", "Forecast Accuracy")
with col2:
    wow_metric("5,000+", "Data Sets Available")
with col3:
    wow_metric("Zero", "ETL Required")
with col4:
    wow_metric("Live", "Data Freshness")

st.markdown("---")

mkt_df = generate_marketplace_data(12)

tab1, tab2, tab3 = st.tabs(["📈 Market Intelligence", "🛒 Marketplace Browser", "🎯 Impact Analysis"])

with tab1:
    st.subheader("Steel Market Intelligence Dashboard")
    st.info("💡 Data from S&P Global Commodity Insights, DAT RateView, and internal systems — unified in Snowflake with zero ETL.")

    fig = go.Figure()
    fig.add_trace(go.Scatter(x=mkt_df['date'], y=mkt_df['hrc_price_per_ton'],
                             name='HRC Price ($/ton)', line=dict(color='#29B5E8', width=3)))
    fig.add_trace(go.Scatter(x=mkt_df['date'], y=mkt_df['scrap_price'],
                             name='Scrap Price ($/ton)', line=dict(color='#FF6B35', width=2)))
    fig.add_trace(go.Scatter(x=mkt_df['date'], y=mkt_df['freight_index'] * 7,
                             name='Freight Index (scaled)', line=dict(color='#11567F', width=2, dash='dot')))
    fig.update_layout(
        title='Multi-Source Market Data (Unified in Snowflake)',
        hovermode='x unified', height=400,
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        yaxis_title='Price ($/ton)',
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    fig.update_xaxes(gridcolor='#f0f0f0')
    fig.update_yaxes(gridcolor='#f0f0f0')
    st.plotly_chart(fig, use_container_width=True)

    c1, c2 = st.columns(2)
    with c1:
        fig_margin = go.Figure()
        fig_margin.add_trace(go.Scatter(
            x=mkt_df['date'], y=mkt_df['internal_margin_pct'],
            fill='tozeroy', name='Margin %',
            fillcolor='rgba(41, 181, 232, 0.2)',
            line=dict(color='#29B5E8')
        ))
        fig_margin.update_layout(title='Internal Margin Trend', height=300,
                                 plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_margin, use_container_width=True)
    with c2:
        fig_demand = go.Figure()
        fig_demand.add_trace(go.Bar(
            x=mkt_df['date'], y=mkt_df['demand_index'],
            marker_color='#11567F', name='Demand Index'
        ))
        fig_demand.update_layout(title='Demand Index', height=300,
                                 plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)')
        st.plotly_chart(fig_demand, use_container_width=True)

with tab2:
    st.subheader("Relevant Marketplace Listings for ClarkDietrich")

    listings = [
        {
            "Provider": "S&P Global",
            "Dataset": "Commodity Insights - Steel Pricing",
            "Description": "Daily HRC, CRC, and coated steel pricing across North American markets",
            "Update Frequency": "Daily",
            "Category": "Commodity Pricing",
            "Relevance": "⭐⭐⭐⭐⭐"
        },
        {
            "Provider": "DAT Freight & Analytics",
            "Dataset": "RateView - Freight Rates",
            "Description": "Real-time spot and contract rates for truck freight by lane",
            "Update Frequency": "Real-time",
            "Category": "Logistics",
            "Relevance": "⭐⭐⭐⭐⭐"
        },
        {
            "Provider": "Dun & Bradstreet",
            "Dataset": "Business Firmographics",
            "Description": "Company profiles, credit scores, and financial health indicators",
            "Update Frequency": "Weekly",
            "Category": "Customer Intelligence",
            "Relevance": "⭐⭐⭐⭐"
        },
        {
            "Provider": "EventWatch AI",
            "Dataset": "Supply Chain Risk Monitor",
            "Description": "Real-time disruption alerts for supply chain events globally",
            "Update Frequency": "Real-time",
            "Category": "Risk Management",
            "Relevance": "⭐⭐⭐⭐"
        },
        {
            "Provider": "Weather Source",
            "Dataset": "OnPoint Weather",
            "Description": "Hyperlocal weather data for construction demand forecasting",
            "Update Frequency": "Hourly",
            "Category": "Demand Signals",
            "Relevance": "⭐⭐⭐⭐"
        },
        {
            "Provider": "US Census Bureau",
            "Dataset": "Construction Spending & Permits",
            "Description": "Monthly construction spending data and building permit trends",
            "Update Frequency": "Monthly",
            "Category": "Market Intelligence",
            "Relevance": "⭐⭐⭐⭐⭐"
        },
    ]
    st.dataframe(listings, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.markdown("**How it works:**")
    st.code("""
-- Access live marketplace data directly in your Snowflake account
-- No ETL, no pipelines, no infrastructure to manage

-- Steel pricing from S&P Global (live-shared)
SELECT trade_date, product, region, price_per_ton
FROM sp_global.steel_pricing.daily_prices
WHERE trade_date >= DATEADD('day', -30, CURRENT_DATE())
  AND product IN ('HRC', 'CRC', 'HDG');

-- Combine with internal data instantly
SELECT
    o.order_date,
    o.product_sku,
    o.quoted_price,
    m.price_per_ton as market_price,
    (o.quoted_price - m.price_per_ton) / m.price_per_ton * 100 as margin_vs_market
FROM internal.sales.orders o
JOIN sp_global.steel_pricing.daily_prices m
    ON o.order_date = m.trade_date
    AND o.steel_type = m.product;
    """, language="sql")

with tab3:
    st.subheader("Forecast Accuracy: Before & After Marketplace Data")

    fig_accuracy = go.Figure()
    fig_accuracy.add_trace(go.Scatter(
        x=mkt_df['date'], y=mkt_df['forecast_accuracy_without_marketplace'],
        name='Without Marketplace Data', line=dict(color='#cccccc', width=3, dash='dash'),
        fill='tonexty'
    ))
    fig_accuracy.add_trace(go.Scatter(
        x=mkt_df['date'], y=mkt_df['forecast_accuracy_with_marketplace'],
        name='With Marketplace Data', line=dict(color='#29B5E8', width=3),
        fill='tonexty', fillcolor='rgba(41,181,232,0.1)'
    ))
    fig_accuracy.update_layout(
        title='Pricing Forecast Accuracy Comparison',
        yaxis_title='Accuracy %', height=400,
        plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
        yaxis_range=[60, 100]
    )
    fig_accuracy.update_xaxes(gridcolor='#f0f0f0')
    fig_accuracy.update_yaxes(gridcolor='#f0f0f0')
    st.plotly_chart(fig_accuracy, use_container_width=True)

    avg_without = mkt_df['forecast_accuracy_without_marketplace'].mean()
    avg_with = mkt_df['forecast_accuracy_with_marketplace'].mean()
    improvement = avg_with - avg_without

    ac1, ac2, ac3 = st.columns(3)
    ac1.metric("Without Marketplace", f"{avg_without:.1f}%")
    ac2.metric("With Marketplace", f"{avg_with:.1f}%", f"+{improvement:.1f}%")
    ac3.metric("Business Impact", "$3.2M", "Reduced over/under-pricing")
