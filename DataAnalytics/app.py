import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import urllib
from sqlalchemy import create_engine, text
from datetime import datetime, timedelta
from plyer import notification  # For System Popups

# --- 1. CONNECTION ---
params = urllib.parse.quote_plus(r'DRIVER={ODBC Driver 17 for SQL Server};SERVER=MYDEVICE;DATABASE=LifeStackDB;Trusted_Connection=yes;')
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}")

st.set_page_config(page_title="LifeStack Pro", layout="wide")
st.title("🛡️ LifeStack: Subscription Lifecycle Manager")

# --- 2. DATA FUNCTIONS ---
def get_data():
    return pd.read_sql("SELECT * FROM v_SubscriptionSummary", engine)

def delete_sub(sub_id):
    with engine.connect() as conn:
        conn.execute(text(f"DELETE FROM Subscriptions WHERE SubID = {sub_id}"))
        conn.commit()

df = get_data()

# --- 3. SYSTEM NOTIFICATIONS (Over other apps) ---
if not df.empty:
    df['ExpiryDate'] = pd.to_datetime(df['ExpiryDate'])
    today = datetime.now().date()
    
    # Check for Today/Tomorrow
    urgent = df[(df['ExpiryDate'].dt.date == today) | (df['ExpiryDate'].dt.date == today + timedelta(days=1))]
    
    if not urgent.empty:
        for _, row in urgent.iterrows():
            # WINDOWS TOAST POPUP
            notification.notify(
                title="🚨 LifeStack: EXPIRING NOW!",
                message=f"{row['ServiceName']} expires today/tomorrow! Check your account.",
                timeout=10
            )
            st.error(f"🚨 URGENT: {row['ServiceName']} expires on {row['ExpiryDate'].strftime('%d %b')}")
        
        # BROWSER BEEP
        st.components.v1.html("""<audio autoplay><source src="https://www.soundjay.com/buttons/beep-01a.mp3" type="audio/mpeg"></audio>""", height=0)
    else:
        st.success("No immediate expirations. All systems clear! ✅")

# --- 4. DATA ENTRY ---
with st.expander("📝 Add New Subscription"):
    with st.form("add_form", clear_on_submit=True):
        c1, c2 = st.columns(2)
        with c1:
            name = st.text_input("Service Name")
            cost = st.number_input("Monthly Cost (₹)", min_value=0.0)
            s_date = st.date_input("Start Date", value=datetime.now())
        with c2:
            duration = st.selectbox("Plan Tenure", [1, 3, 6, 12], format_func=lambda x: f"{x} Month Plan")
            cat_id = st.selectbox("Category", [1,2,3,4], format_func=lambda x: {1:'Streaming', 2:'AI Tools', 3:'Fitness', 4:'Education'}[x])
            rating = st.slider("Rating", 0, 5, 3)
        
        if st.form_submit_button("Save to LifeStack"):
            e_date = s_date + timedelta(days=30 * duration)
            try:
                with engine.connect() as conn:
                    stmt = text("INSERT INTO Subscriptions (ServiceName, CategoryID, MonthlyCost, StartDate, ExpiryDate, UserRating, IsAutoRenew) VALUES (:n, :c, :cost, :s, :e, :r, 1)")
                    conn.execute(stmt, {"n": name, "c": cat_id, "cost": cost, "s": s_date, "e": e_date, "r": rating})
                    conn.commit()
                st.success(f"Added {name}!")
                st.rerun()
            except:
                st.warning("Entry failed. Does this service already exist?")

# --- 5. ANALYTICS & DELETE MANAGEMENT ---
if not df.empty:
    st.markdown("---")
    l, r = st.columns([2, 1])
    
    with l:
        st.subheader("📊 Expenditure Analysis")
        fig, ax = plt.subplots(figsize=(10, 4))
        df.plot(kind='bar', x='ServiceName', y='MonthlyCost', ax=ax, color='#2a9d8f')
        st.pyplot(fig)
    
    with r:
        st.subheader("🗑️ Manage / Delete")
        # Display each subscription with a delete button
        for _, row in df.iterrows():
            col_name, col_btn = st.columns([3, 1])
            col_name.write(f"**{row['ServiceName']}** (₹{row['MonthlyCost']})")
            if col_btn.button("🗑️", key=row['SubID']):
                delete_sub(row['SubID'])
                st.rerun()