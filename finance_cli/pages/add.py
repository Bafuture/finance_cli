"""
添加账目页面
"""
import streamlit as st
from config import CATEGORIES
from models import add_record


def render():
    st.header("📝 添加账目")

    with st.form("add_form", clear_on_submit=True):
        amount = st.number_input("金额（元）", min_value=0.01, step=0.01, format="%.2f")
        col1, col2 = st.columns(2)
        with col1:
            category = st.selectbox("分类", CATEGORIES)
        with col2:
            date = st.date_input("日期")

        note = st.text_input("备注", placeholder="选填")

        submitted = st.form_submit_button("添加")

        if submitted:
            if amount <= 0:
                st.error("金额必须大于 0")
            else:
                add_record(
                    amount=round(amount, 2),
                    category=category,
                    date=str(date),
                    note=note.strip(),
                )
                st.success(f"已添加：{amount:.2f} 元 — {category} — {date}")
                st.rerun()
