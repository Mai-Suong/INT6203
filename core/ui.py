"""Giao diện dùng chung: CSS (nhúng bằng Python), thanh đầu trang, footer và ô nhập tham số thuật toán."""
import html

import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Barlow+Condensed:wght@700;800&display=swap');

:root{
  --navy:#001C44; --teal:#2D99AE; --teal-dark:#0C5776; --peach:#F8DAD0;
  --bg:#f3f5f9; --line:#e3e7ee; --text:#172033; --muted:#64748b;
}

/* ---------- Nền & phông chữ ---------- */
.stApp{background:var(--bg); color:var(--text); font-family:'Inter',system-ui,-apple-system,'Segoe UI',sans-serif;}
header[data-testid="stHeader"], [data-testid="stDecoration"], [data-testid="stToolbar"],
[data-testid="stStatusWidget"], footer{display:none !important;}

/* ---------- Bố cục: thanh/footer rộng 100%, nội dung 80% ---------- */
[data-testid="stMainBlockContainer"], [data-testid="stAppViewBlockContainer"]{
  max-width:100% !important; width:100% !important; padding:0 !important; min-height:100vh;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"],
[data-testid="stAppViewBlockContainer"] > [data-testid="stVerticalBlock"]{
  gap:0 !important; min-height:100vh; display:flex; flex-direction:column;
}
.st-key-page_content{padding:2rem 10% 3rem; flex:1 0 auto;}
div:has(> .st-key-page_content){flex:1 0 auto;}
div:has(> .st-key-site_footer){margin-top:auto;}
@media (max-width:900px){
  .st-key-page_content{padding:1.2rem 1rem 2rem;}
  .st-key-topbar, .st-key-navbar, .st-key-site_footer{padding-left:1rem !important; padding-right:1rem !important;}
}

/* ---------- Thanh trên cùng: chỉ có DimViz và nút Đăng nhập ---------- */
.st-key-topbar{background:var(--navy); padding:.65rem 10%;}
.st-key-topbar [data-testid="stVerticalBlock"]{gap:0;}
.st-key-topbar a, .st-key-topbar a:hover{text-decoration:none !important;}
.st-key-topbar a p{color:#fff !important; margin:0;}
.st-key-brand_link a{display:inline-flex; align-items:center; gap:.6rem; padding:0 !important; background:transparent !important;}
.st-key-brand_link a::before{
  content:"D"; display:inline-flex; align-items:center; justify-content:center; width:2.15rem; height:2.15rem;
  border-radius:50%; background:var(--teal); color:#fff; font-family:'Barlow Condensed',sans-serif; font-weight:800; font-size:1.35rem;
}
.st-key-brand_link a p{font-family:inherit; font-weight:800; font-size:1.5rem; letter-spacing:.3px;}
.st-key-login_link a{border:1px solid rgba(255,255,255,.85); border-radius:6px; padding:.42rem .95rem !important; background:transparent !important; transition:background .15s;}
.st-key-login_link a:hover{background:var(--peach) !important; border-color:var(--peach) !important;}
.st-key-login_link a:hover p, .st-key-login_link a:hover [data-testid="stIconMaterial"]{color:var(--navy) !important;}
.st-key-login_link a p{font-weight:600; font-size:.92rem;}
.st-key-login_link [data-testid="stIconMaterial"]{color:#fff !important;}

/* ---------- Thanh menu trắng ---------- */
.st-key-navbar{background:#fff; border-bottom:1px solid var(--line); padding:0 10%;}
.st-key-navbar [data-testid="stVerticalBlock"], .st-key-navbar [data-testid="stHorizontalBlock"]{gap:.25rem;}
.st-key-navbar a{border-radius:0 !important; border-bottom:3px solid transparent; padding:.95rem .8rem !important; background:transparent !important; text-decoration:none !important;}
.st-key-navbar a p{color:#334155 !important; font-weight:600; font-size:.93rem; margin:0;}
.st-key-navbar a:hover{border-bottom-color:var(--peach);}
.st-key-navbar a:hover p{color:var(--navy) !important;}
[class*="st-key-nav_active"] a{border-bottom-color:var(--teal-dark) !important;}
[class*="st-key-nav_active"] a p{color:var(--teal-dark) !important;}

/* ---------- Footer ---------- */
.st-key-site_footer{background:var(--navy); padding:1.15rem 10%; color:#c9d4e6; font-size:.88rem;}
.st-key-site_footer p{color:#c9d4e6 !important; margin:0;}
.st-key-site_footer b{color:#fff;}

/* ---------- Tiêu đề & chữ ---------- */
.stApp h1, .stApp h2, .stApp h3{color:var(--navy); letter-spacing:-.3px;}
.muted{color:var(--muted);}

/* ---------- Nút ---------- */
[data-testid="stBaseButton-secondary"], [data-testid="stDownloadButton"] button, [data-testid="stBaseButton-secondaryFormSubmit"]{
  background:#fff !important; color:var(--navy) !important; border:1px solid var(--navy) !important;
  border-radius:10px !important; font-weight:600 !important; transition:all .2s ease-in-out !important;
}
[data-testid="stBaseButton-secondary"] p, [data-testid="stDownloadButton"] button p{color:var(--navy) !important;}
[data-testid="stBaseButton-secondary"]:hover, [data-testid="stDownloadButton"] button:hover{
  background:var(--peach) !important; transform:translateY(-1px); box-shadow:0 3px 8px rgba(0,28,68,.12) !important;
}
[data-testid="stBaseButton-primary"], [data-testid="stBaseButton-primaryFormSubmit"]{
  background:var(--navy) !important; color:#fff !important; border:1px solid var(--navy) !important;
  border-radius:10px !important; font-weight:700 !important; transition:all .2s ease-in-out !important;
}
[data-testid="stBaseButton-primary"] p, [data-testid="stBaseButton-primaryFormSubmit"] p{color:#fff !important;}
[data-testid="stBaseButton-primary"]:hover, [data-testid="stBaseButton-primaryFormSubmit"]:hover{
  background:var(--peach) !important; border-color:var(--peach) !important; transform:translateY(-1px);
}
[data-testid="stBaseButton-primary"]:hover p, [data-testid="stBaseButton-primaryFormSubmit"]:hover p{color:var(--navy) !important;}
[data-testid="stBaseButton-primary"]:disabled{opacity:.45;}

/* ---------- Thẻ ---------- */
.hero{padding:2.2rem 2.4rem; border-radius:18px; background:linear-gradient(120deg,#eaf2ff 0%,#f7fbff 65%,#eff6ff 100%); border:1px solid #dbeafe;}
.hero h1{font-size:2.35rem; line-height:1.18; color:#102a56; margin-bottom:.7rem;}
.algo-card{background:#fff; border:1px solid var(--navy); border-radius:16px; padding:18px; min-height:205px; box-sizing:border-box; display:flex; flex-direction:column;}
.algo-code{font-size:28px; font-weight:800; color:var(--teal-dark); margin-bottom:3px;}
.algo-full{font-size:17px; color:#475569; font-weight:650; min-height:44px;}
.algo-desc{font-size:15px; color:var(--muted); line-height:1.5; margin-top:8px;}
.feature-card{background:var(--teal); border:1px solid var(--navy); border-radius:16px; padding:18px; min-height:175px; box-sizing:border-box; color:var(--navy);}
.feature-card .muted{color:#000 !important; font-weight:400;}
/* Thẻ "Các chức năng chính" bấm được: cả thẻ là một liên kết */
[class*="st-key-feat_"]{position:relative; background:var(--teal); border:1px solid var(--navy); border-radius:16px; padding:18px; min-height:175px; transition:all .2s ease-in-out;}
[class*="st-key-feat_"]:hover{background:var(--peach); transform:translateY(-2px); box-shadow:0 6px 14px rgba(0,28,68,.15);}
[class*="st-key-feat_"] a{padding:0 !important; background:transparent !important; text-decoration:none !important;}
[class*="st-key-feat_"] *{position:static !important;}
[class*="st-key-feat_"] a::after{z-index:5; content:""; position:absolute; inset:0; border-radius:16px;}
[class*="st-key-feat_"] a p{color:var(--navy) !important; font-size:21px !important; font-weight:700 !important; margin:0;}
[class*="st-key-feat_"] [data-testid="stMarkdownContainer"] p{color:#000; font-size:15px;}
.tag{display:inline-block; padding:3px 10px; border-radius:20px; font-size:11px; font-weight:700; margin-top:auto; align-self:flex-start;}
div[data-testid="stMetric"]{background:#fff; border:1px solid var(--line); padding:12px 14px; border-radius:12px;}

/* ---------- Trang đăng nhập ---------- */
.st-key-login_card{max-width:400px; margin:2rem auto 1rem; background:#fff; border:1px solid var(--line); border-radius:10px; padding:1.3rem 1.5rem 1.6rem; box-shadow:0 1px 3px rgba(16,24,40,.06);}
.login-title{display:flex; align-items:center; justify-content:center; gap:.55rem; margin:.2rem 0 1.1rem;
  font-family:'Barlow Condensed','Impact',sans-serif; font-weight:800; font-size:2.35rem; letter-spacing:.5px; text-transform:uppercase; color:#1b2230; line-height:1;}
.login-title svg{width:2.1rem; height:2.1rem;}
.st-key-login_card [data-testid="stForm"]{border:0 !important; padding:0 !important;}
.st-key-login_card [data-testid="stBaseButton-primaryFormSubmit"]{width:100%; padding:.6rem 0;}
/* ẩn chữ 'Press Enter to submit form' */
[data-testid="InputInstructions"]{display:none !important;}
/* viền xanh khi focus */
div[data-baseweb="input"]:focus-within, div[data-baseweb="base-input"]:focus-within{
  border-color:#86b7fe !important; box-shadow:0 0 0 .22rem rgba(13,110,253,.22) !important;}

/* ---------- Header khi Admin đã đăng nhập (trang khách) ---------- */
.st-key-topbar_admin{gap:.9rem !important;}
.topbar-user{display:inline-flex; align-items:center; gap:.4rem; color:#fff; font-weight:600; font-size:.92rem;}
.topbar-user svg{width:1.05rem; height:1.05rem;}
.st-key-header_logout button, .st-key-admin_logout button{
  background:#fff !important; color:var(--navy) !important; border:1px solid #fff !important; border-radius:6px !important;
  padding:.35rem .95rem !important; font-weight:700 !important; min-height:0 !important;}
.st-key-header_logout button p, .st-key-admin_logout button p{color:var(--navy) !important; font-size:.92rem;}
.st-key-header_logout button:hover, .st-key-admin_logout button:hover{background:var(--peach) !important; border-color:var(--peach) !important; transform:none;}

/* ---------- Trang Quản trị ---------- */
.st-key-admin_topbar{background:var(--navy); padding:.65rem 10%; overflow:visible;}
.st-key-admin_topbar [data-testid="stElementContainer"], .st-key-admin_topbar [data-testid="stMarkdownContainer"]{overflow:visible !important;}
.st-key-admin_topbar [data-testid="stVerticalBlock"]{gap:0;}
.admin-brand{display:inline-flex; align-items:center; gap:.6rem; padding:.2rem 0 .3rem;}
.admin-logo{display:inline-flex; align-items:center; justify-content:center; width:2.15rem; height:2.15rem; border-radius:50%;
  background:var(--teal); color:#fff; font-family:'Barlow Condensed',sans-serif; font-weight:800; font-size:1.35rem;}
.admin-title{color:#fff; font-family:'Barlow Condensed',sans-serif; font-weight:800; font-size:1.7rem; letter-spacing:.6px; text-transform:uppercase; line-height:1.5; padding:.1rem 0 .2rem;}
.st-key-admin_actions{gap:1rem !important;}
.st-key-admin_view_site a{display:inline-flex; align-items:center; gap:.35rem; padding:0 !important; background:transparent !important; text-decoration:none !important;}
.st-key-admin_view_site a p, .st-key-admin_view_site [data-testid="stIconMaterial"]{color:#dbe5f5 !important; font-size:.92rem; margin:0;}
.st-key-admin_view_site a:hover p, .st-key-admin_view_site a:hover [data-testid="stIconMaterial"]{color:#fff !important; text-decoration:underline;}
.st-key-admin_content{flex:1 0 auto; padding:0;}
div:has(> .st-key-admin_content){flex:1 0 auto;}
.st-key-admin_shell{padding:1.8rem 10% 3rem;}
[data-testid="stHorizontalBlock"]:has(> [data-testid="stColumn"] .st-key-admin_sidebar){gap:1.6rem !important; align-items:flex-start;}
.st-key-admin_sidebar{background:#fff; border:1px solid var(--line); border-radius:12px; padding:.8rem;}
.st-key-admin_sidebar, .st-key-admin_sidebar [data-testid="stVerticalBlock"]{gap:.3rem !important;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"] > div, .st-key-admin_sidebar [data-testid="stBaseButton-secondary"] [data-testid="stMarkdownContainer"]{justify-content:flex-start !important; text-align:left !important; width:100%;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"] p{text-align:left;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"]{width:100% !important; justify-content:flex-start !important;}
.st-key-admin_sidebar [data-testid="stElementContainer"], .st-key-admin_sidebar [data-testid="stButton"]{width:100% !important;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"] > div, .st-key-admin_sidebar [data-testid="stBaseButton-secondary"] > div > span{display:flex !important; justify-content:flex-start !important; width:100% !important;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"]{
  width:100%; justify-content:flex-start !important; background:transparent !important; border:0 !important; box-shadow:none !important;
  border-radius:6px !important; padding:.45rem .65rem !important; transform:none !important; font-weight:600 !important;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"] p{color:#334155 !important; font-size:.9rem;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"]:hover{background:var(--peach) !important;}
.st-key-admin_sidebar [data-testid="stBaseButton-secondary"]:hover p{color:var(--navy) !important;}
[class*="st-key-adm_nav_active"] [data-testid="stBaseButton-secondary"]{background:var(--navy) !important;}
[class*="st-key-adm_nav_active"] [data-testid="stBaseButton-secondary"] p, [class*="st-key-adm_nav_active"] [data-testid="stIconMaterial"]{color:#fff !important;}
.st-key-admin_main{padding:0;}
.st-key-admin_main h1{font-size:1.9rem; margin-bottom:.2rem;}
.adm-card{background:#fff; border:1px solid var(--line); border-radius:12px; padding:1rem 1.2rem;}
.adm-badge{display:inline-block; padding:2px 10px; border-radius:20px; font-size:11px; font-weight:700;}
.adm-on{background:#dcfce7; color:#166534;}
.adm-off{background:#fee2e2; color:#991b1b;}
.adm-edited{background:#fef3c7; color:#b45309;}
@media (max-width:900px){ .st-key-admin_shell{padding:1rem 1rem 2rem;} .st-key-admin_topbar{padding:.55rem 1rem;} }

/* ---------- Lưới thẻ (máy tính: nhiều cột; điện thoại: xem khối @media bên dưới) ---------- */
.st-key-home_flow{display:grid !important; grid-template-columns:minmax(0,1fr) auto minmax(0,1fr) auto minmax(0,1fr); gap:.7rem; align-items:center;}
.st-key-home_feats{display:grid !important; grid-template-columns:repeat(4,minmax(0,1fr)); gap:1rem;}
.st-key-algo_grid{display:grid !important; grid-template-columns:repeat(3,minmax(0,1fr)); gap:1rem; align-items:stretch;}
.st-key-algo_grid [class*="_cell_"]{height:100%;}
/* Thẻ cao đều nhau trong cùng một hàng (nút nằm thẳng hàng) */
.st-key-algo_grid [class*="_cell_"] > [data-testid="stElementContainer"]:has(.algo-card),
.st-key-algo_grid [class*="_cell_"] > [data-testid="stElementContainer"]:has(.algo-card) [data-testid="stMarkdown"],
.st-key-algo_grid [class*="_cell_"] > [data-testid="stElementContainer"]:has(.algo-card) [data-testid="stMarkdownContainer"],
.st-key-home_flow > [data-testid="stElementContainer"]:has(.flow-card),
.st-key-home_flow > [data-testid="stElementContainer"]:has(.flow-card) [data-testid="stMarkdown"],
.st-key-home_flow > [data-testid="stElementContainer"]:has(.flow-card) [data-testid="stMarkdownContainer"]{display:flex; flex-direction:column; flex:1 1 auto; width:100%;}
.st-key-algo_grid .algo-card, .st-key-home_flow .flow-card{flex:1 1 auto;}
.st-key-home_flow{align-items:stretch !important;}
.st-key-home_flow > [data-testid="stElementContainer"]:has(.flow-arrow){align-self:center;}
.st-key-home_feats{align-items:stretch;}
.st-key-home_feats > *, .st-key-home_feats [class*="st-key-feat_"]{height:100%; box-sizing:border-box;}
.flow-card{border:1px solid var(--navy); border-radius:16px; padding:18px; min-height:150px; box-sizing:border-box; text-align:center;}
.flow-card .fi{font-size:28px;}
.flow-card b{color:#001C44;}
.flow-card p{color:#0C5776; margin-top:6px;}
.flow-arrow{text-align:center; color:#2563eb; font-size:28px;}
[class*="st-key-feat_"] a p{white-space:normal !important; line-height:1.25;}
/* Menu ba gạch chỉ hiện trên điện thoại */
.st-key-nav_menu, .st-key-admin_menu_m{display:none;}
.st-key-nav_menu [data-testid="stPopover"] button, .st-key-admin_menu_m [data-testid="stPopover"] button{
  background:transparent !important; border:1px solid rgba(255,255,255,.55) !important; color:#fff !important; padding:.3rem .6rem !important; min-height:0 !important;}
.st-key-nav_menu [data-testid="stPopover"] button p, .st-key-nav_menu [data-testid="stPopover"] button span{color:#fff !important; font-size:.85rem;}
.st-key-admin_menu_m [data-testid="stPopover"] button{background:#fff !important; border:1px solid var(--navy) !important;}
.st-key-admin_menu_m [data-testid="stPopover"] button p, .st-key-admin_menu_m [data-testid="stPopover"] button span{color:var(--navy) !important;}

/* ---------- Điện thoại (màn hẹp) ---------- */
@media (max-width:640px){
  .stApp h1{font-size:1.65rem !important; line-height:1.2 !important;}
  .stApp h2{font-size:1.4rem !important;}
  .stApp h3{font-size:1.2rem !important; line-height:1.3 !important;}
  .hero{padding:1.2rem 1.1rem;}
  .hero h1{font-size:1.65rem; margin-bottom:.5rem;}
  .hero p{font-size:.95rem; line-height:1.5;}
  /* Menu: ẩn hàng menu ngang, dùng nút ba gạch */
  .st-key-navbar{display:none !important;}
  .st-key-nav_menu{display:block;}
  .st-key-topbar_left{gap:.6rem !important;}
  .st-key-brand_link a p{font-size:1.25rem;}
  .st-key-site_footer{font-size:.8rem;}
  div[data-testid="stMetric"]{padding:8px 10px;}
  /* Quản trị: ẩn thanh bên, dùng nút ba gạch */
  .st-key-admin_menu_m{display:block; margin-bottom:.6rem;}
  .st-key-admin_shell [data-testid="stColumn"]:has(.st-key-admin_sidebar){display:none !important;}
  /* "Từ dữ liệu nhiều chiều...": một hàng ngang, thu nhỏ thẻ */
  .st-key-home_flow{gap:.25rem;}
  .flow-card{padding:8px 4px; min-height:118px; display:flex; flex-direction:column; justify-content:center;}
  .flow-card .fi{font-size:20px;}
  .flow-card b{font-size:11px; line-height:1.25; display:block;}
  .flow-card p{font-size:10.5px; margin-top:3px;}
  .flow-arrow{font-size:18px;}
  /* "Các chức năng chính": 2 hàng, mỗi hàng 2 thẻ */
  .st-key-home_feats{grid-template-columns:repeat(2,minmax(0,1fr)); gap:.6rem;}
  [class*="st-key-feat_"]{min-height:0; padding:12px;}
  [class*="st-key-feat_"] a p{font-size:14px !important; white-space:normal !important; line-height:1.25 !important;}
  [class*="st-key-feat_"] a{overflow:visible !important;}
  [class*="st-key-feat_"] [data-testid="stMarkdownContainer"] p{font-size:12.5px; line-height:1.4;}
  /* "9 thuật toán": mỗi hàng 2 thẻ */
  .st-key-algo_grid{grid-template-columns:repeat(2,minmax(0,1fr)); gap:.6rem;}
  .algo-card{min-height:0; padding:12px;}
  .algo-code{font-size:20px;}
  .algo-full{font-size:12.5px; min-height:0; line-height:1.3;}
  .algo-desc{font-size:12px; line-height:1.4; margin-top:4px; margin-bottom:6px;}
  .tag{font-size:10px; padding:2px 8px;}
  .st-key-algo_grid [data-testid="stBaseButton-secondary"], .st-key-algo_grid [data-testid="stBaseButton-primary"]{padding:.35rem .3rem; min-height:0;}
  .st-key-algo_grid [data-testid="stBaseButton-secondary"] p, .st-key-algo_grid [data-testid="stBaseButton-primary"] p{font-size:.72rem; line-height:1.25;}
}
/* Màn hình cảm ứng: chạm kéo trên biểu đồ 2D không phóng to nhầm, để cuộn trang được */
@media (hover:none) and (pointer:coarse){
  .js-plotly-plot .draglayer .nsewdrag{pointer-events:none !important;}
  .js-plotly-plot .modebar{display:none !important;}
}
"""


USER_ICON = ("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16' fill='currentColor'>"
             "<path d='M11 6a3 3 0 1 1-6 0 3 3 0 0 1 6 0'/>"
             "<path fill-rule='evenodd' d='M0 8a8 8 0 1 1 16 0A8 8 0 0 1 0 8m8-7a7 7 0 0 0-5.468 11.37C3.242 11.226 4.805 10 8 10s4.757 1.225 5.468 2.37A7 7 0 0 0 8 1'/></svg>")


def logout():
    """Gọi bằng on_click của nút Đăng xuất (chạy trước khi ứng dụng vẽ lại)."""
    st.session_state.admin_authenticated = False
    st.session_state.pop("admin_user", None)


def inject_css():
    st.markdown(f"<style>{CSS}</style>", unsafe_allow_html=True)


def render_header(home_page, nav_pages, login_page, logged_in=False, current_page=None):
    """Hàng 1 (nền xanh đậm): logo DimViz + nút Đăng nhập (hoặc, khi Admin đã đăng nhập: Quản trị · tên · Đăng xuất).
    Hàng 2 (nền trắng): menu chính."""
    with st.container(key="topbar"):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center", key="topbar_row"):
            with st.container(horizontal=True, vertical_alignment="center", key="topbar_left", width="content"):
                # Nút ba gạch: chỉ hiện trên điện thoại, chứa các mục của menu chính
                with st.container(key="nav_menu", width="content"):
                    with st.popover("Menu", icon=":material/menu:"):
                        for label, page in nav_pages.items():
                            st.page_link(page, label=label)
                with st.container(key="brand_link", width="content"):
                    st.page_link(home_page, label="DimViz")
            if logged_in:
                with st.container(horizontal=True, vertical_alignment="center", key="topbar_admin", width="content"):
                    with st.container(key="login_link", width="content"):
                        st.page_link(login_page, label="Quản trị", icon=":material/dashboard:")
                    st.markdown(f"<span class='topbar-user'>{USER_ICON}{html.escape(st.session_state.get('admin_user') or 'admin')}</span>",
                                unsafe_allow_html=True)
                    st.button("Đăng xuất", key="header_logout", on_click=logout)
            else:
                with st.container(key="login_link", width="content"):
                    st.page_link(login_page, label="Đăng nhập", icon=":material/person:")
    with st.container(key="navbar"):
        with st.container(horizontal=True, key="navbar_row"):
            for i, (label, page) in enumerate(nav_pages.items()):
                active = current_page is not None and page.url_path == current_page.url_path
                with st.container(key=f"nav_{'active' if active else 'item'}_{i}", width="content"):
                    st.page_link(page, label=label)


def render_admin_header(home_page):
    """Thanh đầu trang của khu quản trị: [logo D + Quản trị] ........ [Xem trang web · tên · Đăng xuất]."""
    with st.container(key="admin_topbar"):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center", key="admin_topbar_row"):
            st.markdown("<div class='admin-brand'><span class='admin-logo'>D</span><span class='admin-title'>Quản trị</span></div>",
                        unsafe_allow_html=True)
            with st.container(horizontal=True, vertical_alignment="center", key="admin_actions", width="content"):
                with st.container(key="admin_view_site", width="content"):
                    st.page_link(home_page, label="Xem trang web", icon=":material/open_in_new:")
                st.markdown(f"<span class='topbar-user'>{USER_ICON}{html.escape(st.session_state.get('admin_user') or 'admin')}</span>",
                            unsafe_allow_html=True)
                with st.container(key="admin_logout", width="content"):
                    st.button("Đăng xuất", key="admin_logout_btn", on_click=logout)


def render_footer():
    with st.container(key="site_footer"):
        with st.container(horizontal=True, horizontal_alignment="distribute", vertical_alignment="center"):
            st.markdown("**DimViz** · Sầm Thị Mai Sương · Đồ án Cơ sở ngành")
            st.markdown("Python · Streamlit · scikit-learn · Plotly")


def render_param_inputs(algo, specs, prefix):
    """Vẽ các ô nhập tham số của thuật toán; trả về dict tham số để truyền vào run_algorithm."""
    params = {}
    for spec in specs:
        key = f"{prefix}_{algo}_{spec['key']}"
        if spec["kind"] == "int":
            params[spec["key"]] = st.slider(spec["label"], spec["min"], spec["max"], spec["default"], 1, help=spec["help"], key=key)
        elif spec["kind"] == "float":
            params[spec["key"]] = st.slider(spec["label"], float(spec["min"]), float(spec["max"]), float(spec["default"]),
                                            float(spec.get("step", 0.1)), help=spec["help"], key=key)
        elif spec["kind"] == "bool":
            params[spec["key"]] = st.checkbox(spec["label"], value=spec["default"], help=spec["help"], key=key)
        elif spec["kind"] == "select":
            params[spec["key"]] = st.selectbox(spec["label"], spec["options"], index=spec["options"].index(spec["default"]),
                                               help=spec["help"], key=key)
        elif spec["kind"] == "gamma":
            if params.get("kernel", "rbf") in ("rbf", "poly", "sigmoid"):
                auto = st.checkbox(f"gamma tự động (= 1/số đặc trưng ≈ {spec['default']:.4f})", value=True, key=key + "_auto")
                if auto:
                    params["gamma"] = None
                else:
                    params["gamma"] = st.number_input(spec["label"], min_value=1e-6, max_value=1000.0, value=float(spec["default"]),
                                                      format="%.5f", step=0.01, help=spec["help"], key=key)
    return params


def vn_num(x, nd=2):
    """Định dạng số theo kiểu Việt Nam: dấu phẩy thập phân."""
    return f"{x:,.{nd}f}".replace(",", "X").replace(".", ",").replace("X", ".")


TAG_COLORS = {"Linear": ("#eaf2ff", "#1d4ed8"), "Nonlinear": ("#f1eafe", "#7c3aed")}


def algo_card_html(key, info, desc=True):
    """HTML thẻ thuật toán (đã escape nội dung do Admin nhập)."""
    bg, fg = TAG_COLORS.get(info["group"], TAG_COLORS["Linear"])
    sup = "<span class='tag' style='background:#fef3c7;color:#b45309;margin-left:6px'>Có giám sát</span>" if info["supervised"] else ""
    body = f"<div class='algo-desc'>{html.escape(info['desc'])}</div>" if desc else ""
    return (f"<div class='algo-card'><div class='algo-code'>{html.escape(info.get('label') or key)}</div>"
            f"<div class='algo-full'>{html.escape(info['full'])}</div>{body}"
            f"<div style='margin-top:auto'><span class='tag' style='background:{bg};color:{fg}'>{html.escape(info['group'])}</span>{sup}</div></div>")


def render_theory_box(info, notation):
    """Nội dung khung "Lý thuyết nhanh" (dùng ở trang Trực quan hóa và phần xem trước của Admin)."""
    st.markdown(info["idea"])
    st.latex(info["formula"])
    st.caption(notation.strip())
    a, b = st.columns(2)
    a.markdown("**Ưu điểm**\n" + "\n".join(f"- {t}" for t in info["pros"]))
    b.markdown("**Hạn chế**\n" + "\n".join(f"- {t}" for t in info["cons"]))
    st.info(f"💡 {info['tip']}")
