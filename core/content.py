"""Nội dung do Admin chỉnh sửa (lưu trên đĩa: data_store/content.json).

Catalog gốc (core/catalog.py) luôn giữ nguyên; tệp JSON chỉ lưu *phần khác biệt* so với mặc định, nên
"Khôi phục mặc định" chỉ cần xóa phần ghi đè. Các trường chỉnh được xem EDITABLE_FIELDS.
"""
import copy
import json
import os
from pathlib import Path

from core.catalog import ALGORITHMS

CONTENT_DIR = Path(__file__).resolve().parent.parent / "data_store"
CONTENT_FILE = CONTENT_DIR / "content.json"

GROUPS = ["Linear", "Nonlinear"]
# Không cho sửa "supervised": cờ này quyết định cách chạy thuật toán (LDA cần nhãn), không chỉ là nội dung hiển thị.
TEXT_FIELDS = {"label": 20, "full": 120, "vi": 120, "desc": 400, "intro": 4000, "idea": 4000, "formula": 2000, "tip": 1000}
LIST_FIELDS = ("pros", "cons")
EDITABLE_FIELDS = tuple(TEXT_FIELDS) + LIST_FIELDS + ("group",)
MAX_LIST_ITEMS = 12
MAX_LIST_ITEM_LEN = 300
MAX_GUIDE_LEN = 30000

DEFAULT_GUIDE = r"""
### Quy trình thực nghiệm
1. Mở **Khám phá thuật toán** (hoặc **Trực quan hóa**) và chọn một thuật toán.
2. Chọn dataset mẫu hoặc tải tệp CSV. Dữ liệu chọn ở trang **Dữ liệu** sẽ được dùng sẵn ở các trang khác.
3. Chọn **Label column** nếu muốn tô màu theo lớp; riêng LDA bắt buộc phải có nhãn phân loại.
4. Chọn **Feature columns**. Cột nhãn tự động không nằm trong danh sách đặc trưng.
5. Chọn số chiều đầu ra: 1D, 2D hoặc 3D, và chạy dữ liệu gốc, dữ liệu Z-score hoặc so sánh cả hai.
6. Chỉnh **tham số** của thuật toán nếu có (perplexity, n_neighbors, gamma...).
7. Nhấn nút **Run** để xem biểu đồ, thời gian chạy và các chỉ số chất lượng; có thể tải embedding về dạng CSV.

### Z-score Standardization
Z-score đưa mỗi đặc trưng về trung bình 0 và độ lệch chuẩn 1, theo công thức $z_{ij}=\dfrac{x_{ij}-\bar{x}_j}{s_j}$ với $s_j$ là độ lệch chuẩn mẫu hiệu chỉnh (chia $n-1$). Khi các cột có đơn vị hoặc độ lớn rất khác nhau
(ví dụ cột *proline* ≈ 1000 so với cột khác ≈ 1 trong bộ Wine), dữ liệu gốc sẽ bị cột lớn chi phối. Hãy dùng chế độ
**So sánh cả hai** để thấy sự khác biệt. LDA gần như không bị ảnh hưởng vì nó bất biến với việc co giãn từng đặc trưng.

### Cách đọc biểu đồ
- Trục mới (Dim 1, Dim 2, Dim 3) **không** mang ý nghĩa trực tiếp như các cột ban đầu.
- Với **t-SNE** và **UMAP**, khoảng cách giữa các cụm và kích thước cụm không đáng tin; chỉ nên đọc việc điểm nào đứng gần nhau.
- Thuật toán ngẫu nhiên (t-SNE, UMAP, MDS) dùng hạt giống cố định nên kết quả lặp lại được, nhưng vẫn phụ thuộc tham số.
- **Trustworthiness** (0–1): láng giềng trên biểu đồ có thật sự là láng giềng ở dữ liệu gốc không.
- **Silhouette** (−1…1): các lớp có tách nhau trên biểu đồ không (cần nhãn phân loại).
- **Scree plot** (PCA/SVD): phương sai của từng thành phần; chọn số chiều ở chỗ đường cong bắt đầu phẳng.

### Lưu ý về dữ liệu
- CSV nên có hàng đầu tiên là tên cột. Hỗ trợ dấu phân cách `,` và `;`, mã hóa UTF-8 hoặc Excel tiếng Việt.
- Các Feature columns cần là dữ liệu số. Giá trị thiếu có thể được thay bằng trung vị hoặc loại khỏi quá trình chạy.
- Cột nhãn dạng số có nhiều giá trị khác nhau (hơn 20, như nhãn của Swiss Roll) được coi là **nhãn liên tục** và tô bằng thang màu. LDA không dùng được với loại nhãn này.
- Một số thuật toán chậm với dữ liệu lớn (MDS, t-SNE, Isomap, Kernel PCA) sẽ tự động lấy mẫu ngẫu nhiên và có thông báo.
- Kết quả 1D/2D/3D là embedding để trực quan hóa, không phải dữ liệu để thay thế dữ liệu gốc khi phân tích số liệu.
"""


# ------------------------------------------------------------------ đọc / ghi
def _read() -> dict:
    try:
        data = json.loads(CONTENT_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def _write(data: dict):
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    tmp = CONTENT_FILE.with_suffix(".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(tmp, CONTENT_FILE)


# ------------------------------------------------------------------ thuật toán
def default_algorithm(key: str) -> dict:
    """Bản mặc định (từ catalog) kèm các trường bổ sung label/intro."""
    d = copy.deepcopy(ALGORITHMS[key])
    d["label"] = key
    d["intro"] = d.get("idea", "")
    return d


def _valid(field, value):
    if field == "group":
        return value in GROUPS
    if field in TEXT_FIELDS:
        return isinstance(value, str) and value.strip() != ""
    if field in LIST_FIELDS:
        return isinstance(value, list) and all(isinstance(x, str) for x in value)
    return False


def overrides(key: str) -> dict:
    raw = _read().get("algorithms", {}).get(key, {})
    return {f: v for f, v in raw.items() if f in EDITABLE_FIELDS and _valid(f, v)}


def is_hidden(key: str) -> bool:
    return bool(_read().get("algorithms", {}).get(key, {}).get("hidden", False))


def get_algorithm(key: str) -> dict:
    """Thông tin thuật toán sau khi áp dụng phần Admin đã chỉnh; kèm cờ 'hidden' và 'edited'."""
    d = default_algorithm(key)
    ov = overrides(key)
    # nếu chỉ sửa idea mà chưa sửa intro thì intro vẫn theo mặc định (không tự đổi theo idea)
    d.update(ov)
    d["hidden"] = is_hidden(key)
    d["edited"] = bool(ov)
    return d


def all_algorithms() -> dict:
    """Mọi thuật toán (kể cả đang ẩn), giữ thứ tự của catalog."""
    return {k: get_algorithm(k) for k in ALGORITHMS}


def visible_algorithms() -> dict:
    """Chỉ các thuật toán đang hiển thị trên trang web (dùng cho giao diện của khách)."""
    return {k: v for k, v in all_algorithms().items() if not v["hidden"]}


def save_algorithm(key: str, fields: dict):
    """Lưu các trường đã sửa; trường nào trùng mặc định thì không cần lưu."""
    if key not in ALGORITHMS:
        raise KeyError(key)
    base = default_algorithm(key)
    data = _read()
    entry = data.setdefault("algorithms", {}).setdefault(key, {})
    for f in EDITABLE_FIELDS:
        if f not in fields:
            continue
        v = fields[f]
        if not _valid(f, v):
            raise ValueError(f"Giá trị không hợp lệ cho '{f}'.")
        if f in TEXT_FIELDS:
            v = v.strip()
        if v == base.get(f):
            entry.pop(f, None)
        else:
            entry[f] = v
    _cleanup(data, key)
    _write(data)


def set_hidden(key: str, hidden: bool):
    if key not in ALGORITHMS:
        raise KeyError(key)
    data = _read()
    entry = data.setdefault("algorithms", {}).setdefault(key, {})
    if hidden:
        entry["hidden"] = True
    else:
        entry.pop("hidden", None)
    _cleanup(data, key)
    _write(data)


def reset_algorithm(key: str):
    """Xóa phần chỉnh sửa nội dung của thuật toán (giữ nguyên trạng thái ẩn/hiện)."""
    data = _read()
    entry = data.get("algorithms", {}).get(key, {})
    for f in list(entry):
        if f != "hidden":
            entry.pop(f)
    _cleanup(data, key)
    _write(data)


def _cleanup(data: dict, key: str):
    algos = data.get("algorithms", {})
    if key in algos and not algos[key]:
        algos.pop(key)
    if not algos:
        data.pop("algorithms", None)


# ------------------------------------------------------------------ trang Hướng dẫn
def get_guide() -> str:
    text = _read().get("guide")
    return text if isinstance(text, str) and text.strip() else DEFAULT_GUIDE


def guide_is_edited() -> bool:
    return get_guide() != DEFAULT_GUIDE


def save_guide(text: str):
    text = text.strip("\n")
    if not text.strip():
        raise ValueError("Nội dung hướng dẫn không được để trống.")
    if len(text) > MAX_GUIDE_LEN:
        raise ValueError(f"Nội dung quá dài (tối đa {MAX_GUIDE_LEN:,} ký tự).")
    data = _read()
    if text.strip() == DEFAULT_GUIDE.strip():
        data.pop("guide", None)
    else:
        data["guide"] = text
    _write(data)


def reset_guide():
    data = _read()
    data.pop("guide", None)
    _write(data)


# ------------------------------------------------------------------ thống kê cho Dashboard
def edited_count() -> int:
    n = sum(1 for k in ALGORITHMS if overrides(k))
    return n + (1 if guide_is_edited() else 0)
