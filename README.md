<div align="center">

# DimViz - Trực quan hóa các thuật toán giảm chiều dữ liệu

</div>
---
Dữ liệu thu thập ngày nay thường có hàng chục đến hàng nghìn đặc trưng. Dữ liệu nhiều chiều tốn tài nguyên lưu trữ và tính toán, làm giảm độ chính xác của mô hình học máy vì hiện tượng lời nguyền số chiều, và không thể quan sát trực tiếp bằng mắt. Giảm chiều dữ liệu giúp giữ lại thông tin cốt lõi, loại bỏ nhiễu và đưa dữ liệu về 2D hoặc 3D để quan sát.
Mỗi thuật toán giảm chiều dựa trên một nền tảng toán học khác nhau nên khó hình dung bằng công thức thuần túy.

Mỗi thuật toán giữ một thứ khác nhau nên rất khó hình dung nếu chỉ đọc công thức. **DimViz** cho phép bạn học và chạy chín thuật toán trên cùng một bộ dữ liệu, xem biểu đồ tương tác và so sánh bằng các chỉ số định lượng, mà không phải viết dòng code nào.

<p align="center">
  <img src="docs/ui_home.png" alt="Trang chủ DimViz" width="90%">
</p>

## ✨ Tính năng

| | Tính năng | Mô tả |
|---|---|---|
| 🎉 | **Khám phá thuật toán** | Thẻ giới thiệu chín thuật toán, tìm kiếm và lọc theo nhóm |
| 🎨 | **Trực quan hóa** | Chọn dữ liệu, số chiều 1D, 2D, 3D, bật tắt Z-score, chỉnh tham số, xem biểu đồ tương tác |
| 📚 | **Lý thuyết nhanh** | Công thức và ý tưởng của thuật toán hiển thị ngay cạnh kết quả |
| ⚖️ | **So sánh** | Chạy nhiều thuật toán trên cùng dữ liệu, xem bảng chỉ số và thời gian chạy |
| 📈 | **Chỉ số đánh giá** | Tỷ lệ phương sai, scree plot, trustworthiness, silhouette, thời gian |
| 💡 | **Dữ liệu** | Dataset mẫu, tải CSV của riêng bạn, tải kết quả embedding về CSV |
| 🗝 | **Khu quản trị** | Đăng nhập admin để thêm dataset, ẩn hiện thuật toán, sửa nội dung và trang Hướng dẫn |

<table>
<tr>
<td width="50%"><img src="docs/ui_algo_result.png" alt="Kết quả PCA"><br><sub>Kết quả PCA trên Iris</sub></td>
<td width="50%"><img src="docs/ui_compare.png" alt="So sánh thuật toán"><br><sub>So sánh nhiều thuật toán</sub></td>
</tr>
</table>

## Môi trường thực hiện

![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.67-FF4B4B?logo=streamlit&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9-F7931E?logo=scikitlearn&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-7-3F4F75?logo=plotly&logoColor=white)
![Công thức](https://img.shields.io/badge/ki%E1%BB%83m%20ch%E1%BB%A9ng%20c%C3%B4ng%20th%E1%BB%A9c-29%2F29%20%C4%91%E1%BA%A1t-2e8b57)

## Các thuật toán dùng trong web

| Nhóm | Thuật toán | Ý tưởng trong một câu |
|---|---|---|
| Tuyến tính | **PCA** | Tìm hướng nhìn mà dữ liệu dàn trải nhất |
| Tuyến tính | **LDA** | Tìm hướng tách các lớp nhất, cần nhãn |
| Tuyến tính | **SVD** | Nén bằng cách giữ vài giá trị suy biến lớn nhất |
| Tuyến tính | **MDS** | Dựng bản đồ từ ma trận khoảng cách |
| Phi tuyến | **Isomap** | Đo khoảng cách dọc theo mặt cong thay vì đường chim bay |
| Phi tuyến | **LLE** | Giữ cách mỗi điểm được tái tạo từ láng giềng |
| Phi tuyến | **Kernel PCA** | Nâng dữ liệu lên không gian cao hơn rồi chạy PCA |
| Phi tuyến | **t-SNE** | Giữ xác suất hai điểm là láng giềng, tách cụm rất rõ |
| Phi tuyến | **UMAP** | Giống t-SNE nhưng nhanh hơn và giữ cấu trúc toàn cục tốt hơn |

## Dữ liệu có sẵn

| Dataset | Mẫu | Đặc trưng | Dùng để minh họa |
|---|---|---|---|
| Iris | 150 | 4 | So sánh PCA và LDA |
| Wine | 178 | 13 | Tác dụng của Z-score, so sánh chín thuật toán |
| Breast Cancer | 569 | 30 | Dữ liệu nhiều đặc trưng tương quan cao |
| Digits | 1797 | 64 | t-SNE, UMAP trên ảnh chữ số |
| Swiss Roll | 900 | 3 | Isomap, LLE trải phẳng mặt cuộn |
| Circles | 500 | 2 | Kernel PCA tách hai vòng tròn |
| Moons | 500 | 2 | Kernel PCA tách hai nửa vành trăng |

Ngoài ra bạn có thể tải **CSV** của riêng mình hoặc nhờ admin thêm dataset dùng chung.

## Cài đặt và chạy

**Yêu cầu:** Python 3.13 (3.10 trở lên thường vẫn chạy) và trình duyệt đời mới như Edge hoặc Chrome đã cập nhật.

```bash
# 1. Vào thư mục dự án
cd INT6203

# 2. Tạo và bật môi trường ảo
python -m venv venv
venv\Scripts\Activate.ps1        # Windows PowerShell
# source venv/bin/activate       # macOS / Linux

# 3. Cài thư viện
pip install -r requirements.txt

# 4. Chạy ứng dụng
streamlit run app.py
```

> 💡 **Lần chạy đầu tiên** hơi chậm vì các thư viện như scikit-learn và umap-learn cần nạp.

## Khu quản trị

Tạo tệp `.streamlit/secrets.toml`:

```toml
admin_username = "admin"
admin_password = "mat-khau-cua-ban"
```

Hoặc dùng biến môi trường `DIMVIZ_ADMIN_USER` và `DIMVIZ_ADMIN_PASSWORD`.

Sau khi đăng nhập, admin có thể:

- thêm, đổi tên, xóa **dataset** dùng chung;
- **ẩn hoặc hiện** từng thuật toán và sửa tên, mô tả, nhóm;
- sửa khung **lý thuyết nhanh** của thuật toán và trang **Hướng dẫn**;
- bấm **Khôi phục mặc định** bất cứ lúc nào.

<p align="center"><img src="docs/adm_dash.png" alt="Dashboard quản trị" width="80%"></p>

## Một vài kết quả thực nghiệm

<p align="center"><img src="docs/wine9.png" alt="Chín thuật toán trên Wine" width="75%"><br><sub>Chín thuật toán trên bộ Wine đã chuẩn hóa Z-score</sub></p>

- **Z-score rất quan trọng:** trên Wine, nếu không chuẩn hóa thì thành phần chính thứ nhất giữ tới 99,81% phương sai chỉ vì một đặc trưng có giá trị lớn (proline).
- **PCA không thấy cấu trúc cong:** trên hai vòng tròn đồng tâm, dữ liệu gốc và PCA chỉ đoán đúng khoảng 49%, còn Kernel PCA với hạt nhân RBF đạt **100%**.
- **Chọn $K$ cho Isomap:** trên Swiss Roll, trustworthiness giảm từ 0,998 khi $K=5$ xuống 0,877 khi $K=50$ vì xuất hiện đường nối tắt giữa các lớp cuộn.
- **t-SNE và UMAP** có trustworthiness cao nhất trên Wine (0,963 và 0,953), nhưng chậm hơn PCA hàng trăm lần.

## Cấu trúc thư mục

```text
INT6203/
├── app.py                  # Điểm vào: điều hướng, thanh tiêu đề, chân trang
├── requirements.txt        # Danh sách thư viện
├── page/                   # Mỗi tệp là một trang của ứng dụng
│   ├── home.py             #   Trang chủ
│   ├── data_page.py        #   Dữ liệu
│   ├── explore.py          #   Khám phá thuật toán
│   ├── algorithm.py        #   Trực quan hóa
│   ├── comparison.py       #   So sánh
│   ├── guide.py            #   Hướng dẫn
│   └── admin.py            #   Quản trị
├── core/                   # Phần xử lý, không phụ thuộc giao diện trang
│   ├── algorithms.py       #   Chạy thuật toán và tính chỉ số
│   ├── catalog.py          #   Danh mục chín thuật toán, công thức, tham số
│   ├── data.py             #   Nạp dataset mẫu, CSV, dataset của admin
│   ├── content.py          #   Nội dung do admin chỉnh sửa
│   ├── store.py            #   Lưu dataset của admin vào data_store/
│   ├── plotting.py         #   Biểu đồ Plotly
│   ├── pipeline.py         #   Quy trình chạy thí nghiệm dùng chung
│   ├── ui.py               #   CSS, tiêu đề, chân trang
│   ├── admin_views.py      #   Các màn hình quản trị
│   └── reference.py        #   Cài đặt tham chiếu để kiểm chứng công thức
├── tools/verify_formulas.py  # Chạy 29 phép kiểm chứng
├── .streamlit/             # config.toml và secrets.toml.example
└── page/                   # Ảnh dùng trong README
```

## Các lỗi thường gặp

| Hiện tượng | Cách xử lý |
|---|---|
| Mở `localhost:8501` chỉ thấy **trang trắng** | Trình duyệt quá cũ. Dùng Microsoft Edge hoặc cập nhật Chrome |
| `venv` is not recognized | `venv` là tên thư mục, không phải lệnh. Bật bằng `venv\Scripts\Activate.ps1` |
| PowerShell báo không cho chạy script | Chạy một lần `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| Thiếu thư viện (`ModuleNotFoundError`) | Bật venv rồi chạy lại `pip install -r requirements.txt` |
| Đăng nhập admin không được | Kiểm tra `.streamlit/secrets.toml` có đủ `admin_username`, `admin_password` kèm dấu nháy kép, rồi khởi động lại Streamlit |
| LDA báo lỗi | LDA cần cột nhãn phân loại, số chiều đầu ra tối đa là số lớp trừ 1 |
| MDS, t-SNE, UMAP chạy chậm | Dữ liệu lớn sẽ được lấy mẫu tự động. Có thể giảm số mẫu hoặc số đặc trưng |

## Tài liệu tham khảo

- Jolliffe, *Principal Component Analysis*, Springer, 2002.
- van der Maaten và Hinton, *Visualizing data using t-SNE*, JMLR, 2008.
- McInnes, Healy và Melville, *UMAP*, arXiv:1802.03426, 2018.
- Tenenbaum et al., *A global geometric framework for nonlinear dimensionality reduction*, Science, 2000.
- Roweis và Saul, *Nonlinear dimensionality reduction by locally linear embedding*, Science, 2000.
- Pedregosa et al., *Scikit-learn: Machine learning in Python*, JMLR, 2011.

## Thông tin

- **Sinh viên thực hiện:** Sầm Thị Mai Sương, MSSV 66133236
- **Giảng viên hướng dẫn:** ThS. Nguyễn Hải Triều
- **Trường:** Đại học Nha Trang, Khoa Công nghệ thông tin
- **Học phần:** Đồ án cơ sở ngành, 2026
