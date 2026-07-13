"""
删除账目页面
"""
import streamlit as st
from models import get_record_by_id, delete_record


def render():
    st.header("🗑️ 删除账目")

    # 第一步：输入 ID
    record_id_str = st.text_input("输入要删除的账目 ID", placeholder="例如：1")

    if not record_id_str.strip():
        return

    try:
        record_id = int(record_id_str)
    except ValueError:
        st.error("请输入有效的数字 ID")
        return

    # 第二步：查询并展示记录详情
    record = get_record_by_id(record_id)

    if record is None:
        st.warning(f"未找到 ID 为 {record_id} 的账目")
        return

    st.write("找到以下记录：")
    st.markdown(
        f"""
        | 字段 | 值 |
        |------|----|
        | ID | {record['id']} |
        | 金额 | {record['amount']:.2f} 元 |
        | 分类 | {record['category']} |
        | 日期 | {record['date']} |
        | 备注 | {record['note'] or '（无）'} |
        """
    )

    # 第三步：确认删除
    st.warning("⚠️ 删除后不可恢复")
    if st.button("确认删除"):
        rows = delete_record(record_id)
        if rows > 0:
            st.success(f"已删除 ID={record_id} 的账目")
            st.rerun()
        else:
            st.error("删除失败，请重试")
