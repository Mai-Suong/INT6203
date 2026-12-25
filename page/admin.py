import hmac
import os
import time

import streamlit as st

from core import admin_views
from core.ui import USER_ICON


def _credentials():
    """Lấy tài khoản quản trị từ .streamlit/secrets.toml hoặc biến môi trường. Trả về (user, password) hoặc (None, None)."""
    try:
        user, password = st.secrets.get("admin_username"), st.secrets.get("admin_password")
    except Exception:
        user = password = None
    user = user or os.environ.get("DIMVIZ_ADMIN_USER") or "admin"
    password = password or os.environ.get("DIMVIZ_ADMIN_PASSWORD")
    return (user, password) if password else (None, None)


def _same(a: str, b: str) -> bool:
    return hmac.compare_digest(a.encode("utf-8"), b.encode("utf-8"))


def _login():
    user, password = _credentials()
    with st.container(key="login_card"):
        st.markdown(f"<div class='login-title'>{USER_ICON}<span>Đăng nhập</span></div>", unsafe_allow_html=True)
        with st.form("admin_login", border=False):
            entered_user = st.text_input("Tên đăng nhập")
            entered_pass = st.text_input("Mật khẩu", type="password")  # có sẵn biểu tượng con mắt để hiện/ẩn mật khẩu
            submitted = st.form_submit_button("Đăng nhập", type="primary", width="stretch")
        if submitted:
            if password is None:
                st.error("Chưa cấu hình tài khoản. Hãy tạo .streamlit/secrets.toml (xem secrets.toml.example).")
            elif _same(entered_user.strip(), user) and _same(entered_pass, password):
                st.session_state.admin_authenticated = True
                st.session_state.admin_user = user
                st.session_state.admin_section = "dashboard"
                st.rerun()
            else:
                time.sleep(1)  # làm chậm việc dò mật khẩu
                st.error("Tên đăng nhập hoặc mật khẩu không chính xác.")


def _set_section(section):
    st.session_state.admin_section = section


def _dashboard_shell():
    """Khung quản trị: thanh bên trái (menu) + vùng nội dung của mục đang chọn."""
    sections = {sid: (label, icon, fn) for _, items in admin_views.SECTIONS for sid, label, icon, fn in items}
    current = st.session_state.get("admin_section", "dashboard")
    if current not in sections:
        current = "dashboard"
    with st.container(key="admin_shell"):
        # Điện thoại: thanh bên được thay bằng nút ba gạch (trên máy tính nút này bị ẩn bằng CSS)
        with st.container(key="admin_menu_m"):
            with st.popover(sections[current][0], icon=":material/menu:"):
                for _, items in admin_views.SECTIONS:
                    for sid, label, icon, _ in items:
                        st.button(label, icon=f":material/{icon}:", width="stretch", on_click=_set_section, args=(sid,),
                                  key=f"adm_m_{'active' if sid == current else 'item'}_{sid}")
        side, main = st.columns([1, 4.6])
        with side.container(key="admin_sidebar"):
            for _, items in admin_views.SECTIONS:
                for sid, label, icon, _ in items:
                    st.button(label, icon=f":material/{icon}:", width="stretch", on_click=_set_section, args=(sid,),
                              key=f"adm_nav_{'active' if sid == current else 'item'}_{sid}")
        with main.container(key="admin_main"):
            sections[current][2]()


def render():
    if not st.session_state.get("admin_authenticated"):
        _login()
        return
    _dashboard_shell()


render()
