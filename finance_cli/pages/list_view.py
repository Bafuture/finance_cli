"""
查看账目页面
"""
import streamlit as st
import pandas as pd
from config import CATEGORIES
from models import get_records


def render():
    st.header("📋 查看账目")

    # 筛选条件
    col1, col2 = st.columns(2)
    with col1:
        filter_month = st.text_input(
            "按月份筛选（YYYY-MM，例：2026-07）",
            value="",
            placeholder="留空查看全部",
        )
    with col2:
        category_options = ["全部"] + CATEGORIES
        filter_category = st.selectbox("按分类筛选", category_options)

    # 查询数据
    month = filter_month.strip() if filter_month.strip() else None
    records = get_records(month=month, category=filter_category)

    if not records:
        st.info("暂无记录，去添加一条吧！")
        return

    # 转 DataFrame 展示
    df = pd.DataFrame(records)

    # 重命名列名为中文
    df_display = df.rename(
        columns={
            "id": "ID",
            "amount": "金额（元）",
            "category": "分类",
            "date": "日期",
            "note": "备注",
        }
    )

    # 只展示需要的列
    show_cols = ["ID", "金额（元）", "分类", "日期", "备注"]
    st.dataframe(
        df_display[show_cols],
        use_container_width=True,
        hide_index=True,
    )

    # 底部统计
    total = df["amount"].sum()
    st.caption(f"共 {len(records)} 条记录，合计 {total:.2f} 元")
