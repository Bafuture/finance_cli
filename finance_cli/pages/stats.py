"""
分类统计页面
"""
import streamlit as st
import pandas as pd
from config import CATEGORIES
from models import get_category_stats


def render():
    st.header("📊 分类统计")

    # 月份筛选
    filter_month = st.text_input(
        "按月份筛选（YYYY-MM，例：2026-07）",
        value="",
        placeholder="留空查看全部",
    )

    month = filter_month.strip() if filter_month.strip() else None
    stats = get_category_stats(month=month)

    if not stats:
        st.info("暂无数据")
        return

    # 构建完整统计数据（确保所有 6 个分类都有值）
    stats_map = {s["category"]: s for s in stats}
    total_amount = sum(s["total_amount"] for s in stats)
    total_count = sum(s["count"] for s in stats)

    rows = []
    chart_data = {}
    for cat in CATEGORIES:
        s = stats_map.get(cat)
        if s:
            rows.append(
                {
                    "分类": cat,
                    "金额（元）": round(s["total_amount"], 2),
                    "笔数": s["count"],
                    "占比": f"{s['total_amount'] / total_amount * 100:.1f}%" if total_amount else "0%",
                }
            )
            chart_data[cat] = round(s["total_amount"], 2)
        else:
            rows.append({"分类": cat, "金额（元）": 0.0, "笔数": 0, "占比": "0%"})
            chart_data[cat] = 0.0

    # 柱状图
    st.subheader("各分类支出")
    st.bar_chart(chart_data, horizontal=True)

    # 统计表
    st.subheader("统计详情")
    df = pd.DataFrame(rows)
    st.dataframe(df, use_container_width=True, hide_index=True)

    st.caption(f"共 {total_count} 条记录，合计 {total_amount:.2f} 元")
