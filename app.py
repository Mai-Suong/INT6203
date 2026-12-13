import streamlit as st

from core.ui import inject_css, render_admin_header, render_footer, render_header

st.set_page_config(page_title="Khám phá thuật toán giảm chiều", page_icon="📊", layout="wide", initial_sidebar_state="collapsed")
inject_css()

# Mỗi thuật toán dùng chung một trang thực nghiệm, nội dung thay đổi theo lựa chọn của người dùng.
p_home = st.Page("page/home.py", title="Trang chủ", url_path="home", default=True)
p_data = st.Page("page/data_page.py", title="Dữ liệu", url_path="data")
p_explore = st.Page("page/explore.py", title="Khám phá thuật toán", url_path="algorithms")
p_algorithm = st.Page("page/algorithm.py", title="Trực quan hóa", url_path="visualize")
p_comparison = st.Page("page/comparison.py", title="So sánh", url_path="comparison")
p_guide = st.Page("page/guide.py", title="Hướng dẫn", url_path="guide")
p_admin = st.Page("page/admin.py", title="Đăng nhập", url_path="admin")

pg = st.navigation([p_home, p_data, p_explore, p_algorithm, p_comparison, p_guide, p_admin], position="hidden")

logged_in = st.session_state.get("admin_authenticated", False)
if logged_in and pg.url_path == p_admin.url_path:
    # Khu quản trị: thanh đầu trang riêng (logo D + Quản trị | Xem trang web · tên · Đăng xuất), không có menu của khách (vẫn có footer).
    render_admin_header(home_page=p_home)
    with st.container(key="admin_content"):
        pg.run()
    render_footer()
else:
    render_header(
        home_page=p_home,
        nav_pages={"Trang chủ": p_home, "Dữ liệu": p_data, "Khám phá thuật toán": p_explore,
                   "Trực quan hóa": p_algorithm, "So sánh": p_comparison, "Hướng dẫn": p_guide},
        login_page=p_admin,
        logged_in=logged_in,
        current_page=pg,
    )
    with st.container(key="page_content"):
        pg.run()
    render_footer()
