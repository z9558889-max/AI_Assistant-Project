import streamlit as st
import os
from openai import OpenAI

from database import (
    init_db,
    create_session,
    get_sessions,
    save_message,
    get_messages,
    delete_session
)

init_db()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.deepseek.com"
)

st.set_page_config(page_title="AI助手V2", layout="wide")

# ======================
# 左侧栏（会话管理）
# ======================
with st.sidebar:
    st.title("💬 会话列表")

    if st.button("➕ 新建会话"):
        new_id = create_session()
        st.session_state["session_id"] = new_id
        st.rerun()

    sessions = get_sessions()

    for sid, title in sessions:
        col1, col2 = st.columns([4, 1])

        with col1:
            if st.button(title, key=sid):
                st.session_state["session_id"] = sid
                st.rerun()

        with col2:
            if st.button("🗑", key="del_" + sid):
                delete_session(sid)
                st.rerun()


# ======================
# 初始化 session
# ======================
if "session_id" not in st.session_state:
    sessions = get_sessions()
    if sessions:
        st.session_state["session_id"] = sessions[0][0]
    else:
        st.session_state["session_id"] = create_session()


session_id = st.session_state["session_id"]

st.title("🤖 AI Chat Assistant V2")


# ======================
# 显示聊天历史
# ======================
messages = get_messages(session_id)

for role, msg in messages:
    with st.chat_message(role):
        st.markdown(msg)


# ======================
# 用户输入
# ======================
user_input = st.chat_input("输入你的问题...")

if user_input:
    # 用户消息
    save_message(session_id, "user", user_input)

    with st.chat_message("user"):
        st.markdown(user_input)

    # AI回复
    with st.chat_message("assistant"):
        placeholder = st.empty()
        full_text = ""

        response = client.chat.completions.create(
            model="deepseek-chat",
            messages=[
                {"role": "system", "content": "你是一个专业AI助手，回答简洁清晰"},
                {"role": "user", "content": user_input}
            ]
        )

        answer = response.choices[0].message.content

        # 模拟流式输出
        for char in answer:
            full_text += char
            placeholder.markdown(full_text)

        save_message(session_id, "assistant", full_text)