import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="گزارش تولید بهار ۱۴۰۵", layout="wide")

data = {
    "ماه": ["فروردین", "اردیبهشت", "خرداد"],
    "کل_تولید": [62761.56, 92401.74, 75484.44],
    "روزهای_کاری": [12, 22, 21],
    "kg_نفرساعت": [29.069, 23.696, 21.297],
    "ساواچی": [82, 56, 80],
    "ظرفیت_خالی": [18, 44, 20]
}

df = pd.DataFrame(data)
df["تولید_روزانه"] = (df["کل_تولید"] / df["روزهای_کاری"]).round(1)
df["رنگ"] = ["#FB923C", "#22D3EE", "#A78BFA"]

st.title("📊 گزارش مقایسه‌ای تولید — بهار ۱۴۰۵")

total = df["کل_تولید"].sum()
growth = round(((df.loc[1, "کل_تولید"] - df.loc[0, "کل_تولید"]) / df.loc[0, "کل_تولید"] * 100), 1)

col1, col2, col3, col4 = st.columns(4)
col1.metric("مجموع تولید", f"{total:,.0f} کیلوگرم")
col2.metric("بهترین ماه", "اردیبهشت")
col3.metric("بهترین بهره‌وری", "فروردین")
col4.metric("رشد تولید", f"+{growth}%")

st.divider()

st.subheader("جزئیات هر ماه")
cols = st.columns(3)
for i, row in df.iterrows():
    with cols[i]:
        st.markdown(f"""
        <div style="background:#0F1C2C; padding:20px; border-radius:12px; border-top:5px solid {row['رنگ']}; text-align:center;">
            <h3 style="color:{row['رنگ']};">{row['ماه']}</h3>
            <h2>{row['کل_تولید']:,.0f} kg</h2>
            <p>روزهای کاری: <b>{row['روزهای_کاری']}</b></p>
            <p>تولید روزانه: <b>{row['تولید_روزانه']}</b> kg</p>
            <p>بهره‌وری: <b>{row['kg_نفرساعت']}</b></p>
            <p>ساواچی: <b>{row['ساواچی']}%</b></p>
        </div>
        """, unsafe_allow_html=True)

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(["کل تولید", "تولید روزانه", "بهره‌وری", "ترکیب ساواچی"])

with tab1:
    fig = px.bar(df, x="ماه", y="کل_تولید", color="ماه", color_discrete_sequence=df["رنگ"].tolist())
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    fig = px.bar(df, x="ماه", y="تولید_روزانه", color="ماه", color_discrete_sequence=df["رنگ"].tolist())
    st.plotly_chart(fig, use_container_width=True)

with tab3:
    fig = px.bar(df, x="ماه", y="kg_نفرساعت", color="ماه", color_discrete_sequence=df["رنگ"].tolist())
    st.plotly_chart(fig, use_container_width=True)

with tab4:
    fig = go.Figure()
    for _, row in df.iterrows():
        fig.add_trace(go.Bar(x=[row["ماه"]], y=[row["ساواچی"]], marker_color=row["رنگ"], name="ساواچی"))
        fig.add_trace(go.Bar(x=[row["ماه"]], y=[row["ظرفیت_خالی"]], marker_color="#142030", name="ظرفیت خالی"))
    fig.update_layout(barmode='stack', title="ترکیب تولید")
    st.plotly_chart(fig, use_container_width=True)

st.caption("بهار ۱۴۰۵ - تولید روزانه = کل تولید ÷ روزهای کاری")