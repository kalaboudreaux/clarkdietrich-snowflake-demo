import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
import time
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric

st.set_page_config(page_title="AI Agent | ClarkDietrich", page_icon="🤖", layout="wide")
apply_custom_css()
page_header("🤖 Natural Language AI Agent", "Ask questions in plain English — Cortex Agents generate SQL & insights instantly")

col1, col2, col3, col4 = st.columns(4)
with col1:
    wow_metric("Plain English", "Query Interface")
with col2:
    wow_metric("< 3 sec", "Response Time")
with col3:
    wow_metric("Zero", "SQL Knowledge Needed")
with col4:
    wow_metric("All Data", "Unified Access")

st.markdown("---")

SAMPLE_QUERIES = {
    "What's our margin on 25-gauge studs in the Midwest?": {
        "sql": """SELECT
    p.product_name,
    r.region,
    AVG(o.selling_price - p.cost_per_unit) / AVG(o.selling_price) * 100 AS margin_pct,
    SUM(o.quantity) AS total_units_sold,
    SUM(o.revenue) AS total_revenue
FROM sales.orders o
JOIN products.catalog p ON o.product_id = p.product_id
JOIN geography.regions r ON o.region_id = r.region_id
WHERE p.gauge = 25
  AND p.category = 'Studs'
  AND r.region = 'Midwest'
GROUP BY p.product_name, r.region
ORDER BY margin_pct DESC;""",
        "result": pd.DataFrame({
            'Product': ['3-5/8" Stud 25ga', '4" Stud 25ga', '2-1/2" Stud 25ga'],
            'Region': ['Midwest', 'Midwest', 'Midwest'],
            'Margin %': [17.2, 15.8, 14.3],
            'Units Sold': [45200, 32100, 18900],
            'Revenue': ['$192,100', '$158,835', '$85,050']
        }),
        "insight": "25-gauge studs in the Midwest show healthy margins averaging 15.8%. The 3-5/8\" variant is your strongest performer at 17.2% margin with the highest volume."
    },
    "Show me our top 10 customers by revenue this quarter": {
        "sql": """SELECT
    c.company_name,
    c.industry_segment,
    SUM(o.revenue) AS quarterly_revenue,
    COUNT(DISTINCT o.order_id) AS order_count,
    AVG(o.revenue) AS avg_order_value
FROM sales.orders o
JOIN customers.accounts c ON o.customer_id = c.customer_id
WHERE o.order_date >= DATE_TRUNC('quarter', CURRENT_DATE())
GROUP BY c.company_name, c.industry_segment
ORDER BY quarterly_revenue DESC
LIMIT 10;""",
        "result": pd.DataFrame({
            'Company': ['Turner Construction', 'Skanska USA', 'Holder Construction', 'Whiting-Turner', 'Clark Construction',
                       'Gilbane Building', 'Mortenson', 'Hensel Phelps', 'DPR Construction', 'Brasfield & Gorrie'],
            'Segment': ['Commercial', 'Commercial', 'Mixed-Use', 'Healthcare', 'Government',
                       'Education', 'Industrial', 'Government', 'Technology', 'Healthcare'],
            'Q Revenue': ['$2.4M', '$1.8M', '$1.5M', '$1.3M', '$1.2M', '$980K', '$870K', '$820K', '$750K', '$710K'],
            'Orders': [45, 38, 29, 24, 22, 18, 15, 14, 12, 11],
            'Avg Order': ['$53K', '$47K', '$52K', '$54K', '$55K', '$54K', '$58K', '$59K', '$63K', '$65K']
        }),
        "insight": "Your top 10 customers represent $12.3M in quarterly revenue. Commercial construction dominates, but Healthcare and Government segments show higher average order values — potential for growth targeting."
    },
    "Which products have declining sales trends?": {
        "sql": """WITH monthly_sales AS (
    SELECT
        p.product_name,
        DATE_TRUNC('month', o.order_date) AS month,
        SUM(o.quantity) AS monthly_qty,
        SUM(o.revenue) AS monthly_revenue
    FROM sales.orders o
    JOIN products.catalog p ON o.product_id = p.product_id
    WHERE o.order_date >= DATEADD('month', -6, CURRENT_DATE())
    GROUP BY p.product_name, month
)
SELECT
    product_name,
    REGR_SLOPE(monthly_qty, EXTRACT(EPOCH FROM month)) AS qty_trend,
    AVG(monthly_revenue) AS avg_monthly_revenue
FROM monthly_sales
GROUP BY product_name
HAVING qty_trend < 0
ORDER BY qty_trend ASC
LIMIT 5;""",
        "result": pd.DataFrame({
            'Product': ['1-5/8" Hat Channel 20ga', '6" Track 25ga', '2-1/2" Stud 25ga', '4" Deflection Track', '3-5/8" J-Track'],
            'Trend': ['-12.3%/mo', '-8.7%/mo', '-6.2%/mo', '-4.8%/mo', '-3.1%/mo'],
            'Avg Monthly Rev': ['$45K', '$78K', '$62K', '$35K', '$28K'],
            'Status': ['⚠️ Critical', '⚠️ Declining', '📉 Watch', '📉 Watch', '📉 Watch']
        }),
        "insight": "5 products show declining trends. The 1-5/8\" Hat Channel 20ga is critical at -12.3%/month — investigate if this is a seasonal pattern, competitor pricing, or a product substitution trend."
    },
    "What's our delivery performance by plant?": {
        "sql": """SELECT
    w.plant_name,
    COUNT(*) AS total_deliveries,
    SUM(CASE WHEN d.actual_delivery <= d.promised_delivery THEN 1 ELSE 0 END) AS on_time,
    ROUND(on_time / total_deliveries * 100, 1) AS on_time_pct,
    AVG(DATEDIFF('hour', d.ship_time, d.actual_delivery)) AS avg_delivery_hrs
FROM logistics.deliveries d
JOIN warehouses.plants w ON d.origin_plant_id = w.plant_id
WHERE d.delivery_date >= DATEADD('month', -3, CURRENT_DATE())
GROUP BY w.plant_name
ORDER BY on_time_pct DESC;""",
        "result": pd.DataFrame({
            'Plant': ['Columbus, OH', 'Chester, WV', 'Middletown, OH'],
            'Total Deliveries': [1245, 892, 1067],
            'On-Time': [1158, 814, 948],
            'On-Time %': [93.0, 91.3, 88.8],
            'Avg Delivery (hrs)': [18.5, 22.3, 24.1]
        }),
        "insight": "Columbus leads at 93% on-time with fastest average delivery. Middletown at 88.8% may benefit from route optimization — the 24.1 hour average suggests potential for improvement."
    },
}

st.subheader("Ask Your Data Anything")

suggested = st.selectbox(
    "💬 Try a sample question or type your own below:",
    [""] + list(SAMPLE_QUERIES.keys()),
    format_func=lambda x: "Select a sample question..." if x == "" else x
)

user_query = st.text_input(
    "Or type your own question:",
    value=suggested if suggested else "",
    placeholder="e.g., What were total sales last month by region?"
)

if user_query and st.button("🔍 Ask the AI Agent", type="primary", use_container_width=True):
    with st.status("🤖 Cortex Agent Processing...", expanded=True) as status:
        st.write("Understanding your question...")
        time.sleep(0.5)
        st.write("Identifying relevant tables and joins...")
        time.sleep(0.4)
        st.write("Generating optimized SQL...")
        time.sleep(0.3)
        st.write("Executing query...")
        time.sleep(0.4)
        st.write("Formatting results...")
        time.sleep(0.2)
        status.update(label="✅ Complete!", state="complete")

    if user_query in SAMPLE_QUERIES:
        query_data = SAMPLE_QUERIES[user_query]
    else:
        query_data = {
            "sql": f"""-- AI-Generated SQL for: "{user_query}"
SELECT
    product_category,
    region,
    SUM(revenue) as total_revenue,
    COUNT(*) as order_count,
    AVG(margin_pct) as avg_margin
FROM sales.unified_analytics
WHERE order_date >= DATEADD('month', -3, CURRENT_DATE())
GROUP BY product_category, region
ORDER BY total_revenue DESC;""",
            "result": pd.DataFrame({
                'Category': ['Studs', 'Track', 'Channels', 'Angles', 'Accessories'],
                'Region': ['Midwest', 'Northeast', 'Southeast', 'West', 'Midwest'],
                'Revenue': ['$4.2M', '$3.1M', '$2.8M', '$1.9M', '$1.4M'],
                'Orders': [892, 654, 521, 387, 298],
                'Avg Margin': ['16.2%', '14.8%', '15.5%', '13.9%', '18.1%']
            }),
            "insight": "Based on your question, here's an analysis of recent performance across product categories and regions. The data shows Studs as the dominant category, with Accessories showing the best margins."
        }

    st.markdown("---")

    with st.expander("🔧 Generated SQL (Cortex Analyst)", expanded=False):
        st.code(query_data["sql"], language="sql")

    st.markdown("### 📊 Results")
    st.dataframe(query_data["result"], use_container_width=True, hide_index=True)

    st.markdown("### 💡 AI Insight")
    st.info(query_data["insight"])

    if user_query in SAMPLE_QUERIES and "Revenue" in str(query_data["result"].columns.tolist()):
        result_df = query_data["result"].copy()
        if 'Q Revenue' in result_df.columns:
            result_df['revenue_numeric'] = result_df['Q Revenue'].str.replace(r'[\$MK,]', '', regex=True).astype(float)
            fig = px.bar(result_df.head(5), x='Company', y='revenue_numeric',
                        title='Top 5 Customers - Quarterly Revenue',
                        color_discrete_sequence=['#29B5E8'])
            fig.update_layout(height=300, plot_bgcolor='rgba(0,0,0,0)', paper_bgcolor='rgba(0,0,0,0)',
                            yaxis_title='Revenue ($M)')
            st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("### 🎯 How Cortex Agents Work")
st.markdown("""
| Component | Role |
|-----------|------|
| **Cortex Analyst** | Converts natural language → SQL on structured data |
| **Cortex Search** | RAG over unstructured documents (specs, contracts, manuals) |
| **Cortex Agents** | Orchestrates multi-step reasoning across both |
| **MCP Protocol** | Extends context to external systems (ERP, CRM) |

**No custom ML infrastructure needed.** Works directly with your data in Snowflake.
""")
