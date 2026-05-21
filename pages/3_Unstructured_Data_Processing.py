import streamlit as st
import plotly.graph_objects as go
import numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric
from utils.data_generator import generate_skid_data

st.set_page_config(page_title="Unstructured Data | ClarkDietrich", page_icon="📷", layout="wide")
apply_custom_css()
page_header("📷 Unstructured Data Processing", "Infrared cameras + AI for optimized skid packing & quality control")

col1, col2, col3, col4 = st.columns(4)
with col1:
    wow_metric("+18%", "Space Utilization")
with col2:
    wow_metric("-20%", "Downtime Reduction")
with col3:
    wow_metric("97%", "AI Classification Accuracy")
with col4:
    wow_metric("$1.2M", "Annual Shipping Savings")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📦 Skid Packing Optimizer", "🔍 IR Camera Analysis", "🧠 Cortex AI Classification"])

with tab1:
    st.subheader("\"Tetris\" Skid Packing - Before vs. After AI Optimization")
    st.info("💡 Snowflake processes infrared camera measurements of steel bundles to optimize how products are packed on skids — like solving a Tetris puzzle for maximum efficiency.")

    items = generate_skid_data()
    np.random.seed(42)

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("#### ❌ Unoptimized (Manual)")
        fig_bad = go.Figure()
        skid_w, skid_h = 20, 16
        fig_bad.add_shape(type="rect", x0=0, y0=0, x1=skid_w, y1=skid_h,
                         line=dict(color="#999", width=2), fillcolor="rgba(0,0,0,0.02)")
        x_pos, y_pos = 1, 1
        max_h_row = 0
        colors_bad = ['#ffcccc', '#ffdddd', '#ffe0e0', '#fff0f0', '#ffd0d0', '#ffe5e5',
                      '#ffccdd', '#ffddee', '#ffeedd', '#ffeecc', '#ffddd0', '#ffe0d0']
        for i, item in enumerate(items):
            if x_pos + item['width'] > skid_w - 1:
                x_pos = 1
                y_pos += max_h_row + 1
                max_h_row = 0
            if y_pos + item['height'] > skid_h - 1:
                break
            fig_bad.add_shape(type="rect", x0=x_pos, y0=y_pos,
                             x1=x_pos + item['width'], y1=y_pos + item['height'],
                             fillcolor=colors_bad[i % len(colors_bad)],
                             line=dict(color="#cc0000", width=1))
            fig_bad.add_annotation(x=x_pos + item['width']/2, y=y_pos + item['height']/2,
                                  text=f"{item['width']}×{item['height']}", showarrow=False,
                                  font=dict(size=9, color="#660000"))
            x_pos += item['width'] + 1
            max_h_row = max(max_h_row, item['height'])

        fig_bad.update_layout(
            height=350, showlegend=False,
            xaxis=dict(range=[0, skid_w], showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(range=[0, skid_h], showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x"),
            plot_bgcolor='rgba(255,240,240,0.3)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_bad, use_container_width=True)
        st.metric("Space Utilization", "62%", "-18%", delta_color="inverse")

    with c2:
        st.markdown("#### ✅ AI-Optimized (Snowflake Cortex)")
        fig_good = go.Figure()
        fig_good.add_shape(type="rect", x0=0, y0=0, x1=skid_w, y1=skid_h,
                          line=dict(color="#999", width=2), fillcolor="rgba(0,0,0,0.02)")

        sorted_items = sorted(items, key=lambda x: x['height'] * x['width'], reverse=True)
        colors_good = ['#cceeff', '#b3e6ff', '#99ddff', '#80d4ff', '#66ccff', '#4dc3ff',
                       '#33bbff', '#1ab2ff', '#00aaff', '#0099e6', '#0088cc', '#0077b3']
        placements = []
        y_cursor = 1
        row_items = []
        row_width = 0
        row_height = 0
        for i, item in enumerate(sorted_items):
            if row_width + item['width'] <= skid_w - 2:
                row_items.append((item, row_width + 1, y_cursor))
                row_width += item['width']
                row_height = max(row_height, item['height'])
            else:
                y_cursor += row_height
                row_width = 0
                row_height = item['height']
                row_items.append((item, 1, y_cursor))
                row_width = item['width']

        for idx, (item, x, y) in enumerate(row_items):
            if y + item['height'] <= skid_h:
                fig_good.add_shape(type="rect", x0=x, y0=y,
                                  x1=x + item['width'], y1=y + item['height'],
                                  fillcolor=colors_good[idx % len(colors_good)],
                                  line=dict(color="#0077b3", width=1))
                fig_good.add_annotation(x=x + item['width']/2, y=y + item['height']/2,
                                       text=f"{item['width']}×{item['height']}", showarrow=False,
                                       font=dict(size=9, color="#003d5c"))

        fig_good.update_layout(
            height=350, showlegend=False,
            xaxis=dict(range=[0, skid_w], showgrid=False, zeroline=False, showticklabels=False),
            yaxis=dict(range=[0, skid_h], showgrid=False, zeroline=False, showticklabels=False, scaleanchor="x"),
            plot_bgcolor='rgba(240,248,255,0.3)',
            paper_bgcolor='rgba(0,0,0,0)',
            margin=dict(l=10, r=10, t=10, b=10)
        )
        st.plotly_chart(fig_good, use_container_width=True)
        st.metric("Space Utilization", "80%", "+18%")

    st.markdown("---")
    mc1, mc2, mc3 = st.columns(3)
    mc1.metric("Skids per Shipment", "12 → 10", "-2 skids saved")
    mc2.metric("Shipping Cost/Load", "$4,200 → $3,500", "-$700")
    mc3.metric("Annual Savings (est.)", "$1.2M", "Based on 1,700 shipments/yr")

with tab2:
    st.subheader("Infrared Camera Steel Dimension Analysis")
    st.info("💡 Cortex AI COMPLETE Multimodal analyzes infrared images alongside structured data — no external tools needed.")

    np.random.seed(88)
    sensor_data = []
    for i in range(8):
        sensor_data.append({
            'Bundle ID': f'BDL-{2000 + i}',
            'Width (in)': round(np.random.choice([3.625, 4.0, 6.0, 2.5]) + np.random.uniform(-0.02, 0.02), 3),
            'Height (in)': round(np.random.choice([1.25, 1.625, 2.0]) + np.random.uniform(-0.01, 0.01), 3),
            'Length (ft)': np.random.choice([8, 10, 12, 14]),
            'Temperature (°F)': round(np.random.uniform(68, 85), 1),
            'Confidence': f"{np.random.uniform(95, 99.5):.1f}%",
            'Status': np.random.choice(['✅ Pass', '✅ Pass', '✅ Pass', '⚠️ Review'], p=[0.7, 0.1, 0.1, 0.1])
        })

    st.dataframe(sensor_data, use_container_width=True, hide_index=True)

    st.markdown("**Simulated IR Camera Output:**")
    fig_ir = go.Figure()
    x_vals = np.linspace(0, 10, 50)
    for bundle in range(4):
        y_offset = bundle * 2.5
        heights = np.ones(50) * np.random.choice([1.25, 1.625, 2.0])
        heights += np.random.randn(50) * 0.02
        fig_ir.add_trace(go.Scatter(
            x=x_vals, y=heights + y_offset,
            mode='lines', fill='tozeroy' if bundle == 0 else 'tonexty',
            name=f'Bundle {bundle + 1}',
            line=dict(width=1)
        ))
    fig_ir.update_layout(
        title="IR Camera Cross-Section Profile (Simulated)",
        height=300, plot_bgcolor='#1a1a2e', paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='#29B5E8'),
        xaxis=dict(title="Width (inches)", gridcolor='#333'),
        yaxis=dict(title="Height Profile", gridcolor='#333')
    )
    st.plotly_chart(fig_ir, use_container_width=True)

with tab3:
    st.subheader("Cortex AI Document & Image Classification")

    classification_results = [
        {"Input": "Steel bundle image #4521", "Classification": "25ga 3-5/8\" Stud", "Confidence": "98.7%", "Action": "Route to Line A"},
        {"Input": "Dimensional scan BDL-2003", "Classification": "20ga 6\" Track", "Confidence": "96.2%", "Action": "Route to Line B"},
        {"Input": "Quality photo QC-8891", "Classification": "Surface defect detected", "Confidence": "94.1%", "Action": "Flag for inspection"},
        {"Input": "Packing manifest PDF", "Classification": "Standard shipment", "Confidence": "99.3%", "Action": "Auto-approve"},
        {"Input": "IR thermal scan TS-112", "Classification": "Temperature nominal", "Confidence": "97.8%", "Action": "Continue processing"},
    ]
    st.dataframe(classification_results, use_container_width=True, hide_index=True)

    st.code("""
-- Snowflake Cortex AI: Classify steel products from camera images
SELECT
    image_id,
    SNOWFLAKE.CORTEX.COMPLETE(
        'claude-3-5-sonnet',
        'Classify this steel product image. Return: product_type, gauge, dimensions, quality_status',
        image_url
    ) as classification_result,
    SNOWFLAKE.CORTEX.COMPLETE(
        'claude-3-5-sonnet',
        'Measure the steel bundle dimensions from this infrared image',
        ir_image_url
    ) as dimension_measurement
FROM manufacturing.camera_feeds
WHERE capture_time > DATEADD('hour', -1, CURRENT_TIMESTAMP());
    """, language="sql")
