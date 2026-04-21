import streamlit as st
import mysql.connector
import pandas as pd
import matplotlib.pyplot as plt
import time

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="MF Tracker", layout="wide")

# ---------------- AUTO REFRESH ----------------
refresh_rate = st.sidebar.slider("Auto Refresh (sec)", 0, 30, 0)

if refresh_rate > 0:
    time.sleep(refresh_rate)
    st.rerun()

# ---------------- STYLE ----------------
st.markdown("""
<style>
.main {
    background-color: #0e1117;
}
.stMetric {
    background-color: #1c1f26;
    padding: 15px;
    border-radius: 10px;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

# ---------------- DB QUERY FUNCTION ----------------
def run_query(query, params=None):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Soumyasree2927",
        database="mf_project"
    )

    df = pd.read_sql(query, conn, params=params)
    conn.close()
    return df

# ---------------- TITLE ----------------
st.title("📊 Mutual Fund Portfolio Tracker")
st.caption("Track your investments, returns, and performance")
st.markdown("---")

# ---------------- ADD INVESTMENT ----------------
st.subheader("➕ Add Investment")

top_funds = run_query("""
SELECT scheme_name
FROM nav_data
GROUP BY scheme_name
ORDER BY MAX(nav) DESC
LIMIT 10
""")

col1, col2 = st.columns(2)

with col1:
    scheme = st.selectbox("🏆 Select Fund", top_funds['scheme_name'])

with col2:
    investment = st.number_input("💰 Investment Amount (₹)", min_value=0.0)

if st.button("🚀 Invest", use_container_width=True):

    if investment <= 0:
        st.warning("Enter valid investment amount")
    else:
        df = run_query("""
        SELECT scheme_name, nav 
        FROM nav_data
        WHERE scheme_name = %s
        ORDER BY date DESC
        LIMIT 1
        """, (scheme,))

        if not df.empty:
            nav = df.iloc[0]['nav']
            units = investment / nav

            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="Soumyasree2927",
                database="mf_project"
            )

            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO portfolio 
                (scheme_name, investment_amount, purchase_nav, units, date_added)
                VALUES (%s, %s, %s, %s, CURDATE())
            """, (scheme, investment, nav, units))

            conn.commit()
            cursor.close()
            conn.close()

            st.success(f"✅ Invested in {scheme}")

st.markdown("---")

# ---------------- PORTFOLIO ----------------
st.subheader("📁 Your Portfolio")

portfolio_df = run_query("""
SELECT 
    p.id,
    p.scheme_name,
    SUM(p.investment_amount) AS investment,
    SUM(p.units) AS units,
    MAX(n.nav) AS current_nav,
    (SUM(p.units) * MAX(n.nav)) AS current_value,
    (SUM(p.units) * MAX(n.nav) - SUM(p.investment_amount)) AS profit
FROM portfolio p
JOIN (
    SELECT scheme_name, nav
    FROM nav_data n1
    WHERE date = (
        SELECT MAX(date)
        FROM nav_data n2
        WHERE n1.scheme_name = n2.scheme_name
    )
) n
ON n.scheme_name = p.scheme_name
GROUP BY p.scheme_name, p.id;
""")

if portfolio_df.empty:
    st.info("No investments yet. Add one above 👆")

else:
    # ---------------- FILTERS ----------------
    st.sidebar.header("Filters")

    selected_funds = st.sidebar.multiselect(
        "Select Funds",
        portfolio_df['scheme_name'].unique(),
        default=portfolio_df['scheme_name'].unique()
    )

    portfolio_df = portfolio_df[
        portfolio_df['scheme_name'].isin(selected_funds)
    ]

    # ---------------- DATA QUALITY ----------------
    if portfolio_df['investment'].isnull().sum() > 0:
        st.error("Missing investment values!")

    # ---------------- METRICS ----------------
    total_investment = portfolio_df['investment'].sum()
    total_value = portfolio_df['current_value'].sum()
    total_profit = total_value - total_investment
    profit_pct = (total_profit / total_investment) * 100 if total_investment else 0

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Investment", f"₹{total_investment:,.2f}")
    col2.metric("📈 Value", f"₹{total_value:,.2f}")
    col3.metric("📊 Profit", f"₹{total_profit:,.2f}")
    col4.metric("📊 Return %", f"{profit_pct:.2f}%")

    st.markdown("---")

    # ---------------- TABLE ----------------
    st.dataframe(portfolio_df, use_container_width=True)

    # ---------------- BAR CHART ----------------
    st.subheader("📊 Investment Distribution")
    bar_df = portfolio_df.groupby("scheme_name")["investment"].sum()
    st.bar_chart(bar_df)

    # ---------------- PIE CHART ----------------
    st.subheader("🥧 Allocation")
    fig, ax = plt.subplots()
    portfolio_df.groupby("scheme_name")["investment"].sum().plot.pie(
        autopct='%1.1f%%', ax=ax
    )
    ax.set_ylabel("")
    st.pyplot(fig)

    # ---------------- EXPORT ----------------
    csv = portfolio_df.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Download CSV", csv, "portfolio.csv")

st.markdown("---")

# ---------------- DELETE ----------------
st.subheader("🗑️ Remove Investment")

ids = portfolio_df['id'].unique() if not portfolio_df.empty else []

delete_id = st.selectbox("Select ID to delete", ids)

if st.button("Delete", use_container_width=True):
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Soumyasree2927",
        database="mf_project"
    )

    cursor = conn.cursor()

    cursor.execute("DELETE FROM portfolio WHERE id = %s", (delete_id,))
    conn.commit()

    cursor.close()
    conn.close()

    st.success("Deleted successfully!")