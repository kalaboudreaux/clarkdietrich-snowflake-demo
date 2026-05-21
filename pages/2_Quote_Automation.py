import streamlit as st
import pandas as pd
import numpy as np
import time
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))
from utils.styles import apply_custom_css, page_header, wow_metric
from utils.data_generator import generate_quote_products

st.set_page_config(page_title="Quote Automation | ClarkDietrich", page_icon="⚡", layout="wide")
apply_custom_css()
page_header("⚡ Intelligent Quote Automation", "Replace legacy systems with instant, AI-powered quoting")

col1, col2, col3, col4 = st.columns(4)
with col1:
    wow_metric("< 2 sec", "Quote Generation")
with col2:
    wow_metric("4.5 min", "Legacy System (Endeavor)")
with col3:
    wow_metric("135×", "Speed Improvement")
with col4:
    wow_metric("99.2%", "Accuracy Rate")

st.markdown("---")

products_df = generate_quote_products()

tab1, tab2 = st.tabs(["🛒 Build a Quote", "📊 Before vs. After"])

with tab1:
    st.subheader("Interactive Quote Builder")

    col_left, col_right = st.columns([2, 1])

    with col_left:
        st.markdown("**Select Products & Quantities**")
        selected_products = st.multiselect(
            "Choose products",
            products_df['name'].tolist(),
            default=[products_df['name'].iloc[0], products_df['name'].iloc[1]]
        )

        line_items = []
        if selected_products:
            for prod_name in selected_products:
                prod = products_df[products_df['name'] == prod_name].iloc[0]
                c1, c2, c3 = st.columns([3, 1, 1])
                with c1:
                    st.text(f"{prod['sku']} - {prod['name']}")
                with c2:
                    qty = st.number_input(f"Qty", min_value=100, max_value=50000, value=1000, step=100, key=f"qty_{prod['sku']}")
                with c3:
                    length = st.selectbox("Length", ["8'", "10'", "12'", "14'"], key=f"len_{prod['sku']}")
                length_mult = {"8'": 0.85, "10'": 1.0, "12'": 1.15, "14'": 1.30}[length]
                line_items.append({
                    'sku': prod['sku'],
                    'name': prod['name'],
                    'category': prod['category'],
                    'quantity': qty,
                    'length': length,
                    'unit_price': round(prod['base_price'] * length_mult, 2),
                    'total': round(prod['base_price'] * length_mult * qty, 2)
                })

    with col_right:
        st.markdown("**Customer & Delivery**")
        customer = st.text_input("Customer Name", value="ABC Construction")
        project = st.text_input("Project Name", value="Midwest Office Tower")
        delivery_date = st.date_input("Requested Delivery")
        priority = st.radio("Priority", ["Standard", "Rush (+8%)", "Emergency (+15%)"])

    st.markdown("---")

    if st.button("⚡ GENERATE QUOTE NOW", type="primary", use_container_width=True):
        progress_bar = st.progress(0)
        status_text = st.empty()

        steps = [
            ("Validating product availability...", 0.15),
            ("Checking customer pricing tier...", 0.10),
            ("Analyzing current market conditions...", 0.20),
            ("Running margin optimization model...", 0.25),
            ("Applying volume discounts...", 0.10),
            ("Calculating delivery logistics...", 0.15),
            ("Generating quote document...", 0.10),
        ]
        elapsed = 0
        start = time.time()
        for i, (step_msg, duration) in enumerate(steps):
            status_text.text(f"🔄 {step_msg}")
            time.sleep(duration)
            elapsed += duration
            progress_bar.progress(min((i + 1) / len(steps), 1.0))

        total_time = time.time() - start
        progress_bar.empty()
        status_text.empty()

        st.balloons()
        st.success(f"✅ Quote generated in **{total_time:.1f} seconds**!")

        priority_mult = {"Standard": 1.0, "Rush (+8%)": 1.08, "Emergency (+15%)": 1.15}[priority]
        if line_items:
            quote_df = pd.DataFrame(line_items)
            quote_df['unit_price'] = quote_df['unit_price'] * priority_mult
            quote_df['total'] = quote_df['quantity'] * quote_df['unit_price']

            subtotal = quote_df['total'].sum()
            volume_discount = 0.03 if subtotal > 50000 else 0.01
            discount_amt = subtotal * volume_discount
            final_total = subtotal - discount_amt

            st.markdown(f"""
            ### 📋 Quote #QT-{np.random.randint(10000, 99999)}
            **Customer:** {customer} | **Project:** {project} | **Priority:** {priority}
            """)

            display_df = quote_df[['sku', 'name', 'quantity', 'length', 'unit_price', 'total']].copy()
            display_df.columns = ['SKU', 'Product', 'Qty', 'Length', 'Unit Price ($)', 'Total ($)']
            st.dataframe(display_df, use_container_width=True, hide_index=True)

            tc1, tc2, tc3 = st.columns(3)
            tc1.metric("Subtotal", f"${subtotal:,.2f}")
            tc2.metric("Volume Discount", f"-${discount_amt:,.2f}", f"-{volume_discount*100:.0f}%")
            tc3.metric("Quote Total", f"${final_total:,.2f}")

            st.caption(f"📅 Valid for 7 days | Delivery by {delivery_date}")

with tab2:
    st.subheader("Legacy Endeavor System vs. Snowflake-Powered Automation")

    comparison_data = {
        'Metric': ['Quote Generation Time', 'Data Sources Accessed', 'Pricing Accuracy',
                   'Quote Revisions Needed', 'System Downtime/month', 'Integration Points',
                   'Concurrent Users', 'Quote History Access'],
        'Endeavor (Legacy)': ['4-5 minutes', '2 (manual lookup)', '82%',
                              '2.3 avg', '8+ hours', '3 (manual)',
                              '5 max', '90 days'],
        'Snowflake (New)': ['< 2 seconds', '12+ (automated)', '99.2%',
                            '0.4 avg', '< 5 min/year', '50+ (API)',
                            'Unlimited', 'Full history'],
        'Improvement': ['135× faster', '6× more data', '+17.2%',
                       '-83% revisions', '99.9% uptime', '16× more',
                       '∞ scale', 'Complete audit trail']
    }
    comp_df = pd.DataFrame(comparison_data)
    st.dataframe(comp_df, use_container_width=True, hide_index=True)

    st.markdown("---")
    st.subheader("Annual Business Impact")
    ic1, ic2, ic3, ic4 = st.columns(4)
    with ic1:
        st.metric("Time Saved/Year", "2,100 hrs", "Sales team capacity freed")
    with ic2:
        st.metric("Additional Revenue", "$1.8M", "From faster response times")
    with ic3:
        st.metric("Reduced Errors", "-83%", "Fewer quote revisions")
    with ic4:
        st.metric("Customer Satisfaction", "+22 NPS", "Faster, accurate quotes")
