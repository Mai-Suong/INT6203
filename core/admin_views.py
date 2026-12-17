"""Các mục của khu quản trị (chỉ được gọi sau khi Admin đã đăng nhập, xem page/admin.py)."""
import numpy as np
import streamlit as st

from core import content, store
from core.catalog import NOTATION
from core.data import NO_LABEL, SAMPLE_DATASETS, guess_label_col, read_csv_bytes
from core.ui import algo_card_html, render_theory_box


def _bump(prefix):
    """Tăng "phiên bản" của khóa widget để form nạp lại giá trị mặc định (dùng sau khi khôi phục)."""
    st.session_state[f"{prefix}_ver"] = st.session_state.get(f"{prefix}_ver", 0) + 1


def _ver(prefix):
    return st.session_state.get(f"{prefix}_ver", 0)


def _flash(msg):
    """Lưu thông báo để hiện sau khi trang vẽ lại (cần vẽ lại để danh sách/bản xem trước cập nhật)."""
    st.session_state["adm_flash"] = msg


def _header(title, sub):
    st.title(title)
    msg = st.session_state.pop("adm_flash", None)
    if msg:
        st.success(msg)


def _badge(on, text_on="Đang hiển thị", text_off="Đang ẩn"):
    return f"<span class='adm-badge {'adm-on' if on else 'adm-off'}'>{text_on if on else text_off}</span>"


def _go(section):
    st.session_state.admin_section = section


# ------------------------------------------------------------------ Dashboard
def dashboard():
    _header("Dashboard", "Tổng quan về các thuật toán, dataset và nội dung đã chỉnh sửa.")
    allalgo = content.all_algorithms()
    shown = sum(1 for v in allalgo.values() if not v["hidden"])
    cols = st.columns(4)
    cols[0].metric("Thuật toán đang hiển thị", f"{shown} / {len(allalgo)}")
    cols[1].metric("Thuật toán đang ẩn", len(allalgo) - shown)
    cols[2].metric("Dataset do Admin thêm", len(store.list_custom()))
    cols[3].metric("Mục nội dung đã chỉnh sửa", content.edited_count())

    st.markdown("#### Thuật toán")
    st.dataframe(
        [{"Thuật toán": k, "Tên đầy đủ": v["full"], "Nhóm": v["group"],
          "Trạng thái": "Đang hiển thị" if not v["hidden"] else "Đang ẩn",
          "Nội dung": "Đã chỉnh sửa" if v["edited"] else "Mặc định"} for k, v in allalgo.items()],
        hide_index=True, width="stretch")

    st.markdown("#### Lối tắt")
    c = st.columns(4)
    c[0].button("Khám phá thuật toán", icon=":material/extension:", width="stretch", on_click=_go, args=("explore",), key="dash_go_explore")
    c[1].button("Trực quan hóa", icon=":material/monitoring:", width="stretch", on_click=_go, args=("visualize",), key="dash_go_visualize")
    c[2].button("Hướng dẫn", icon=":material/menu_book:", width="stretch", on_click=_go, args=("guide",), key="dash_go_guide")
    c[3].button("Dataset", icon=":material/database:", width="stretch", on_click=_go, args=("datasets",), key="dash_go_datasets")


# ------------------------------------------------------------------ Khám phá thuật toán
def _toggle_hidden(key):
    content.set_hidden(key, not st.session_state[f"adm_show_{key}"])


def explore_editor():
    _header("Khám phá thuật toán", "Chỉnh sửa thông tin hiển thị trên thẻ thuật toán ở trang Khám phá thuật toán. Bật/tắt để ẩn/hiện thuật toán trên trang web.")
    allalgo = content.all_algorithms()

    st.markdown("#### Danh sách thuật toán")
    head = st.columns([1.1, 3, 1.3, 1.5, 1.5])
    for c, t in zip(head, ["Thuật toán", "Tên đầy đủ", "Nhóm", "Nội dung", "Hiển thị"]):
        c.markdown(f"<span class='muted' style='font-size:.8rem;font-weight:700'>{t.upper()}</span>", unsafe_allow_html=True)
    for k, v in allalgo.items():
        c = st.columns([1.1, 3, 1.3, 1.5, 1.5], vertical_alignment="center")
        c[0].markdown(f"**{v['label']}**")
        c[1].markdown(f"{v['full']}  \n<span class='muted' style='font-size:.85rem'>{v['vi']}</span>", unsafe_allow_html=True)
        c[2].markdown(v["group"])
        c[3].markdown("<span class='adm-badge adm-edited'>Đã chỉnh sửa</span>" if v["edited"] else "<span class='muted'>Mặc định</span>",
                      unsafe_allow_html=True)
        c[4].toggle("Hiển thị", value=not v["hidden"], key=f"adm_show_{k}", on_change=_toggle_hidden, args=(k,),
                    label_visibility="collapsed", help="Tắt để tạm ẩn thuật toán khỏi trang web (không xóa).")

    st.markdown("---")
    st.markdown("#### Chỉnh sửa thông tin")
    key = st.selectbox("Chọn thuật toán", list(allalgo), format_func=lambda k: f"{allalgo[k]['label']} · {allalgo[k]['full']}", key="adm_exp_pick")
    cur = allalgo[key]
    default = content.default_algorithm(key)
    pref = f"adm_exp_{key}"
    v = _ver(pref)
    with st.form(f"{pref}_form_{v}"):
        c1, c2 = st.columns(2)
        label = c1.text_input("Tên hiển thị ngắn", value=cur["label"], max_chars=content.TEXT_FIELDS["label"],
                              help="Chữ lớn trên thẻ, ví dụ PCA. Mã thuật toán bên trong không đổi.")
        group = c2.selectbox("Nhóm thuật toán", content.GROUPS, index=content.GROUPS.index(cur["group"]))
        full = st.text_input("Tên đầy đủ (tiếng Anh)", value=cur["full"], max_chars=content.TEXT_FIELDS["full"])
        vi = st.text_input("Tên tiếng Việt", value=cur["vi"], max_chars=content.TEXT_FIELDS["vi"])
        desc = st.text_area("Mô tả ngắn (hiện trên thẻ)", value=cur["desc"], max_chars=content.TEXT_FIELDS["desc"], height=90)
        save = st.form_submit_button("Lưu thay đổi", type="primary")
    if save:
        fields = dict(label=label, group=group, full=full, vi=vi, desc=desc)
        empty = [n for n, x in fields.items() if n != "group" and not x.strip()]
        if empty:
            st.error("Các ô không được để trống: " + ", ".join(empty) + ".")
        else:
            content.save_algorithm(key, fields)
            _flash("Đã lưu. Trang web hiển thị nội dung mới ngay.")
            st.rerun()
    b1, b2 = st.columns([1, 3])
    if b1.button("Khôi phục mặc định", key=f"{pref}_reset", disabled=not cur["edited"]):
        content.reset_algorithm(key)
        _bump(pref)
        st.rerun()
    st.markdown("**Xem trước thẻ**")
    shown = content.get_algorithm(key)
    st.markdown(algo_card_html(key, shown), unsafe_allow_html=True)


# ------------------------------------------------------------------ Trực quan hóa (Lý thuyết nhanh)
def theory_editor():
    _header("Trực quan hóa", "Chỉnh sửa khung \"Lý thuyết nhanh\" hiển thị ở đầu trang Trực quan hóa của từng thuật toán.")
    allalgo = content.all_algorithms()
    key = st.selectbox("Chọn thuật toán", list(allalgo), format_func=lambda k: f"{allalgo[k]['label']} · {allalgo[k]['vi']}", key="adm_th_pick")
    cur = allalgo[key]
    pref = f"adm_th_{key}"
    v = _ver(pref)
    left, right = st.columns(2, gap="large")
    with left:
        st.markdown("#### Soạn nội dung")
        with st.form(f"{pref}_form_{v}"):
            idea = st.text_area("Ý tưởng (Markdown)", value=cur["idea"], max_chars=content.TEXT_FIELDS["idea"], height=170)
            formula = st.text_area("Công thức (LaTeX)", value=cur["formula"], max_chars=content.TEXT_FIELDS["formula"], height=110,
                                   help=r"Ví dụ: S=\dfrac{Z^{T}Z}{n-1},\quad S\,v=\lambda v")
            pros = st.text_area("Ưu điểm (mỗi dòng một ý)", value="\n".join(cur["pros"]), height=110)
            cons = st.text_area("Hạn chế (mỗi dòng một ý)", value="\n".join(cur["cons"]), height=110)
            tip = st.text_area("Mẹo sử dụng", value=cur["tip"], max_chars=content.TEXT_FIELDS["tip"], height=80)
            save = st.form_submit_button("Lưu thay đổi", type="primary")
        if save:
            pros_l = [x.strip() for x in pros.splitlines() if x.strip()]
            cons_l = [x.strip() for x in cons.splitlines() if x.strip()]
            errors = []
            if not idea.strip(): errors.append("Ý tưởng")
            if not formula.strip(): errors.append("Công thức")
            if not tip.strip(): errors.append("Mẹo sử dụng")
            if not pros_l: errors.append("Ưu điểm")
            if not cons_l: errors.append("Hạn chế")
            if errors:
                st.error("Các mục không được để trống: " + ", ".join(errors) + ".")
            elif max(len(pros_l), len(cons_l)) > content.MAX_LIST_ITEMS or any(len(x) > content.MAX_LIST_ITEM_LEN for x in pros_l + cons_l):
                st.error(f"Mỗi danh sách tối đa {content.MAX_LIST_ITEMS} ý, mỗi ý tối đa {content.MAX_LIST_ITEM_LEN} ký tự.")
            else:
                content.save_algorithm(key, dict(idea=idea, formula=formula, pros=pros_l, cons=cons_l, tip=tip))
                _flash("Đã lưu. Trang Trực quan hóa hiển thị nội dung mới ngay.")
                st.rerun()
        if st.button("Khôi phục mặc định", key=f"{pref}_reset", disabled=not cur["edited"]):
            content.reset_algorithm(key)
            _bump(pref)
            st.rerun()
    with right:
        st.markdown("#### Xem trước (nội dung đã lưu)")
        with st.container(border=True):
            render_theory_box(content.get_algorithm(key), NOTATION)


# ------------------------------------------------------------------ Hướng dẫn
def guide_editor():
    _header("Hướng dẫn", "Chỉnh sửa nội dung trang Hướng dẫn (cách thực hiện trực quan hóa). Hỗ trợ Markdown và công thức $...$.")
    pref = "adm_guide"
    v = _ver(pref)
    text = st.text_area("Nội dung hướng dẫn (Markdown)", value=content.get_guide(), height=480, key=f"{pref}_text_{v}",
                        max_chars=content.MAX_GUIDE_LEN)
    c1, c2, c3 = st.columns([1, 1.4, 3])
    if c1.button("Lưu", type="primary", key=f"{pref}_save"):
        try:
            content.save_guide(text)
        except ValueError as exc:
            st.error(str(exc))
        else:
            _flash("Đã lưu trang Hướng dẫn.")
            st.rerun()
    if c2.button("Khôi phục mặc định", key=f"{pref}_reset", disabled=not content.guide_is_edited()):
        content.reset_guide()
        _bump(pref)
        st.rerun()
    st.markdown("#### Xem trước")
    with st.container(border=True):
        st.markdown(text)


# ------------------------------------------------------------------ Dataset
def _add_form():
    st.markdown("#### Thêm dataset mới")
    uploaded = st.file_uploader("Tệp CSV", type=["csv"], key="admin_new_file")
    if uploaded is None:
        return
    try:
        df = read_csv_bytes(uploaded.getvalue())
    except Exception as exc:
        st.error(f"Không đọc được CSV: {exc}")
        return
    st.dataframe(df.head(5), width="stretch")
    options = [NO_LABEL] + list(df.columns)
    guess = guess_label_col(df)
    with st.form("admin_add_dataset", clear_on_submit=True):
        name = st.text_input("Tên dataset", value=uploaded.name.rsplit(".", 1)[0])
        label = st.selectbox("Cột nhãn mặc định", options, index=options.index(guess) if guess in options else 0)
        desc = st.text_area("Mô tả (tùy chọn)", max_chars=300)
        ok = st.form_submit_button("Thêm dataset", type="primary")
    if ok:
        err = store.validate_name(name, SAMPLE_DATASETS)
        if err:
            st.error(err)
        elif len(df) < 3 or not len(df.select_dtypes(include=np.number).columns):
            st.error("Dataset cần có ít nhất 3 dòng và 1 cột dạng số.")
        else:
            store.add_dataset(name, df, None if label == NO_LABEL else label, desc)
            st.session_state.pop("admin_new_file", None)
            st.success(f"Đã thêm dataset “{name.strip()}”.")
            st.rerun()


def _manage_list():
    st.markdown("#### Dataset đã thêm")
    custom = store.list_custom()
    if not custom:
        st.info("Chưa có dataset nào do Admin thêm.")
        return
    for i, (name, meta) in enumerate(sorted(custom.items())):
        df = store.load_custom(name)
        with st.expander(f"{name} · {len(df):,} dòng × {len(df.columns)} cột"):
            with st.form(f"admin_edit_{i}"):
                new_name = st.text_input("Tên dataset", value=name)
                options = [NO_LABEL] + list(df.columns)
                cur = meta.get("label") if meta.get("label") in df.columns else NO_LABEL
                label = st.selectbox("Cột nhãn mặc định", options, index=options.index(cur))
                desc = st.text_area("Mô tả", value=meta.get("desc", ""), max_chars=300)
                save = st.form_submit_button("Lưu thay đổi")
            if save:
                err = store.validate_name(new_name, SAMPLE_DATASETS, current=name)
                if err:
                    st.error(err)
                else:
                    store.update_dataset(name, new_name, None if label == NO_LABEL else label, desc)
                    st.rerun()
            confirm = st.checkbox("Tôi chắc chắn muốn xóa dataset này", key=f"admin_confirm_{i}")
            if st.button("🗑️ Xóa dataset", key=f"admin_delete_{i}", disabled=not confirm):
                store.delete_dataset(name)
                st.rerun()


def datasets():
    _header("Dataset", "Dataset thêm ở đây hiển thị cho mọi người dùng.")
    _add_form()
    st.markdown("---")
    _manage_list()


SECTIONS = [
    ("Tổng quan", [("dashboard", "Dashboard", "dashboard", dashboard)]),
    ("Nội dung trang web", [("explore", "Khám phá thuật toán", "extension", explore_editor),
                            ("visualize", "Trực quan hóa", "monitoring", theory_editor),
                            ("guide", "Hướng dẫn", "menu_book", guide_editor)]),
    ("Dữ liệu", [("datasets", "Dataset", "database", datasets)]),
]
