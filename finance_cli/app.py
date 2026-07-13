"""
记账本 — 主入口
"""
import streamlit as st
from db import init_db
from pages import add, list_view, delete, stats


def main():
    st.set_page_config(page_title="记账本", page_icon="💰", layout="wide")

    # 初始化数据库
    init_db()

    # 侧边栏导航
    st.sidebar.title("💰 记账本")
    page = st.sidebar.radio(
        "导航",
        ["📝 添加账目", "📋 查看账目", "🗑️ 删除账目", "📊 分类统计"],
    )

    # 路由到对应页面
    if page == "📝 添加账目":
        add.render()
    elif page == "📋 查看账目":
        list_view.render()
    elif page == "🗑️ 删除账目":
        delete.render()
    elif page == "📊 分类统计":
        stats.render()


if __name__ == "__main__":
    main()
