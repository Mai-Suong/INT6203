import streamlit as st

from core import content
from core.ui import algo_card_html


def render():
    st.title("Khám phá thuật toán")
    algos = content.visible_algorithms()
    if not algos:
        st.info("Hiện chưa có thuật toán nào được hiển thị.")
        return
    c1, c2 = st.columns([3, 1.4])
    query = c1.text_input("Tìm kiếm thuật toán", placeholder="Nhập PCA, t-SNE hoặc tên đầy đủ...").strip().lower()
    group = c2.radio("Nhóm", ["Tất cả"] + content.GROUPS, horizontal=True)
    filtered = [(k, v) for k, v in algos.items()
                if (group == "Tất cả" or v["group"] == group)
                and (query in k.lower() or query in v["label"].lower() or query in v["full"].lower() or query in v["vi"].lower())]
    if not filtered:
        st.info("Không tìm thấy thuật toán phù hợp.")
        return
    cols = st.columns(3)
    for i, (key, info) in enumerate(filtered):
        with cols[i % 3]:
            st.markdown(algo_card_html(key, info), unsafe_allow_html=True)
            with st.expander("Xem giới thiệu"):
                st.markdown(info["intro"])
            if st.button(f"Mở trực quan hóa {info['label']} →", key=f"open_{key}", type="primary", width="stretch"):
                st.session_state.selected_algorithm = key
                st.switch_page("page/algorithm.py")


render()
