"""Kiểm chứng công thức: so sánh cài đặt từ đầu (core/reference.py) với kết quả mà ứng dụng DimViz tạo ra.

Chạy:  python tools/verify_formulas.py            (in bảng kết quả)
       python tools/verify_formulas.py --json kq.json
Độ lệch Procrustes = 0 nghĩa là hai bố cục trùng nhau sau khi xoay/lật/đổi tỉ lệ (kết quả của các thuật toán
giảm chiều chỉ xác định đến phép xoay và đổi dấu trục).
"""
import argparse
import json
import os
import sys
import warnings

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import numpy as np
from scipy.spatial import procrustes
from scipy.spatial.distance import cdist
from sklearn.datasets import make_swiss_roll
from sklearn.manifold import TSNE

from core import reference as ref
from core.algorithms import run_algorithm, zscore
from core.data import _load_builtin


def load(name):
    df = _load_builtin.__wrapped__(name)
    y = df.pop("label").to_numpy()
    return df.to_numpy(float), y


def disparity(A, B):
    return float(procrustes(A, B)[2])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json")
    args = ap.parse_args()
    rows = []

    def add(thuat_toan, du_lieu, chi_so, gia_tri, nguong, ghi_chu=""):
        ok = gia_tri <= nguong
        rows.append(dict(thuat_toan=thuat_toan, du_lieu=du_lieu, chi_so=chi_so, gia_tri=gia_tri, nguong=nguong, dat=bool(ok), ghi_chu=ghi_chu))

    # --- Z-score (n-1) và ma trận hiệp phương sai của dữ liệu đã chuẩn hóa
    X, y = load("Wine")
    Z = zscore(X)
    S = Z.T @ Z / (len(Z) - 1)
    add("Z-score", "Wine", "max|S_jj - 1| (đường chéo của S)", float(np.max(np.abs(np.diag(S) - 1))), 1e-12, "s_j chia cho n-1 nên S_jj = 1 chính xác")
    add("Z-score", "Wine", "max|zscore - công thức|", float(np.max(np.abs(Z - ref.zscore_ref(X)))), 1e-12)

    # --- PCA
    Zs = zscore(X)
    Yref, lam, S = ref.pca_ref(Zs, 2)
    res = run_algorithm("PCA", X, 2, standardize=True)
    add("PCA", "Wine (Z-score)", "Procrustes (Y so với ứng dụng)", disparity(Yref, res["Z"]), 1e-9)
    add("PCA", "Wine (Z-score)", "|Σλ_j - p| (tổng trị riêng = p)", float(abs(lam.sum() - X.shape[1])), 1e-9, "tổng trị riêng của ma trận tương quan bằng số đặc trưng p")
    evr_ref = float(lam[:2].sum() / lam.sum() * 100)
    add("PCA", "Wine (Z-score)", "|phương sai giữ lại - công thức| (%)", abs(evr_ref - float(res["variance"].sum())), 1e-9, f"{evr_ref:.4f}%")

    # --- SVD (định tâm) trùng PCA, và đúng công thức Y = Z V_k = U_k Σ_k
    X, y = load("Digits")
    Yr, sigma = ref.svd_ref(X, 2)
    res = run_algorithm("SVD", X, 2)
    add("SVD", "Digits", "Procrustes (Y so với ứng dụng)", disparity(Yr, res["Z"]), 1e-6)
    pca = run_algorithm("PCA", X, 2)
    add("SVD", "Digits", "Procrustes (SVD định tâm so với PCA)", disparity(res["Z"], pca["Z"]), 1e-6, "định tâm xong thì SVD ≡ PCA")
    evr_svd = float((sigma[:2] ** 2).sum() / (sigma ** 2).sum() * 100)
    add("SVD", "Digits", "|phương sai giữ lại - σ²/Σσ²| (%)", abs(evr_svd - float(res["variance"].sum())), 1e-4, f"{evr_svd:.4f}%")
    nc = run_algorithm("SVD", X, 2, params={"center": False})
    rows.append(dict(thuat_toan="SVD", du_lieu="Digits", chi_so="Phương sai giữ lại khi KHÔNG định tâm (%)", gia_tri=float(nc["variance"].sum()), nguong=None, dat=True,
                     ghi_chu=f"so với {float(pca['variance'].sum()):.2f}% của PCA"))

    # --- LDA
    for ds in ("Iris", "Wine"):
        X, y = load(ds)
        Yr, lam, S_W, S_B = ref.lda_ref(X, y, 2)
        res = run_algorithm("LDA", X, 2, y=y.astype(str))
        add("LDA", ds, "Procrustes (Y so với ứng dụng)", disparity(Yr, res["Z"]), 1e-9)
        add("LDA", ds, "hạng của S_B ≤ C-1", float(max(0, np.linalg.matrix_rank(S_B) - (len(np.unique(y)) - 1))), 0, f"rank(S_B) = {np.linalg.matrix_rank(S_B)}")

    # --- MDS cổ điển (khoảng cách Euclid) ≡ PCA trên dữ liệu định tâm
    X, y = load("Iris")
    Ym, _ = ref.mds_ref(X, 2)
    Yp = run_algorithm("PCA", X, 2)["Z"]
    add("MDS cổ điển", "Iris", "Procrustes (so với PCA)", disparity(Ym, Yp), 1e-9, "MDS cổ điển trên khoảng cách Euclid ≡ PCA")
    # MDS SMACOF (đang dùng trong ứng dụng): hàm stress đúng công thức và không tệ hơn nghiệm cổ điển
    from sklearn.manifold import MDS
    smacof = MDS(n_components=2, random_state=42, init="random", n_init=4, max_iter=1000, n_jobs=1).fit(X)
    st_formula = ref.mds_stress_ref(X, smacof.embedding_)
    add("MDS (SMACOF)", "Iris", "|stress theo công thức - stress_ của scikit-learn|", abs(st_formula - float(smacof.stress_)), 1e-6 * st_formula, f"stress = {st_formula:.4f}")
    st_classic = ref.mds_stress_ref(X, Ym)
    add("MDS (SMACOF)", "Iris", "stress(SMACOF) - stress(MDS cổ điển) ≤ 0", max(0.0, st_formula - st_classic), 0.0,
        f"{st_formula:.4f} so với {st_classic:.4f}")
    rows.append(dict(thuat_toan="MDS (SMACOF)", du_lieu="Iris", chi_so="Độ lệch Procrustes so với MDS cổ điển (thông tin)", gia_tri=disparity(Ym, smacof.embedding_),
                     nguong=None, dat=True, ghi_chu="hai nghiệm gần nhau nhưng không trùng vì tối ưu hai hàm mục tiêu khác nhau"))

    # --- Isomap, LLE, Kernel PCA trên Swiss Roll
    Xs, t = make_swiss_roll(n_samples=600, noise=0.05, random_state=0)
    from sklearn.manifold import Isomap, LocallyLinearEmbedding
    from sklearn.decomposition import KernelPCA
    for K in (10,):
        Yi, _ = ref.isomap_ref(Xs, K, 2)
        Yl = Isomap(n_components=2, n_neighbors=K).fit_transform(Xs)
        add("Isomap", "Swiss Roll (n=600)", f"Procrustes (K={K})", disparity(Yi, Yl), 1e-8)
        Yr, lam = ref.lle_ref(Xs, 12, 2)
        Yl = LocallyLinearEmbedding(n_components=2, n_neighbors=12, random_state=0).fit_transform(Xs)
        add("LLE", "Swiss Roll (n=600)", "Procrustes (K=12)", disparity(Yr, Yl), 1e-6)
    gamma = 1.0 / 3
    Yk, lam = ref.kpca_ref(Xs, gamma, 2)
    Yl = KernelPCA(n_components=2, kernel="rbf", gamma=gamma).fit_transform(Xs)
    add("Kernel PCA (RBF)", "Swiss Roll (n=600)", "Procrustes (γ=1/3)", disparity(Yk, Yl), 1e-6)

    # --- t-SNE: hàm KL tính tay so với kl_divergence_ của scikit-learn (method='exact')
    X, y = load("Iris")
    X = zscore(X)
    perp = 30.0
    model = TSNE(n_components=2, perplexity=perp, method="exact", init="pca", learning_rate="auto", random_state=42)
    Yt = model.fit_transform(X)
    kl, P, Q = ref.tsne_kl_ref(X, Yt, perp)
    add("t-SNE", "Iris (Z-score)", "|KL tự tính - KL của scikit-learn|", abs(kl - float(model.kl_divergence_)), 1e-3, f"KL = {kl:.4f}")
    Pc = ref.tsne_conditional_p(X, perp)
    ent = -np.sum(np.where(Pc > 0, Pc * np.log2(np.where(Pc > 0, Pc, 1)), 0), axis=1)
    add("t-SNE", "Iris (Z-score)", "max|2^{H(P_i)} - perplexity|", float(np.max(np.abs(2 ** ent - perp))), 1e-4, "perplexity = 2^{H(P_i)}")

    # --- UMAP: ρ_i, σ_i và trọng số w_ij tự tính so với fuzzy_simplicial_set của umap-learn (chưa cắt bớt cạnh yếu)
    from umap.umap_ import fuzzy_simplicial_set
    for ds in ("Wine", "Breast Cancer"):
        X, y = load(ds)
        Kn = 15
        graph, sigmas, rhos = fuzzy_simplicial_set(X, Kn, np.random.RandomState(42), "euclidean")
        W, rho_r, sig_r = ref.umap_weights_ref(X, Kn)
        add("UMAP", ds, "max|w_ij tự tính - đồ thị mờ của umap-learn|", float(np.max(np.abs(W - graph.toarray()))), 1e-4)
        add("UMAP", ds, "sai số tương đối lớn nhất của ρ_i", float(np.max(np.abs(rho_r - rhos) / rho_r)), 1e-4, "umap-learn tính khoảng cách bằng float32")
        D = cdist(X, X)
        sums = []
        for i in range(len(X)):
            d = D[i, np.argsort(D[i])[1:Kn]]  # K-1 láng giềng, không kể chính điểm i
            sums.append(np.exp(-np.maximum(d - rho_r[i], 0) / sig_r[i]).sum())
        add("UMAP", ds, "max|Σ_j w_{j/i} - log₂K| (σ_i đã chọn đúng)", float(np.max(np.abs(np.array(sums) - np.log2(Kn)))), 1e-4)
    from umap.umap_ import find_ab_params
    a1, b1 = find_ab_params(1.0, 0.1)
    d = np.linspace(0, 3, 400)
    psi = np.where(d <= 0.1, 1.0, np.exp(-(d - 0.1)))
    add("UMAP", "min_dist = 0,1", "max|v(d) - hàm mục tiêu| (khớp đường cong)", float(np.max(np.abs(1 / (1 + a1 * d ** (2 * b1)) - psi))), 0.05, f"a = {a1:.4f}; b = {b1:.4f}")

    w = max(len(r["thuat_toan"]) for r in rows)
    print(f"{'Thuật toán':<{w}}  {'Dữ liệu':<20} {'Chỉ số':<46} {'Giá trị':>10}  Kết quả")
    for r in rows:
        mark = "ĐẠT" if r["dat"] else "KHÔNG ĐẠT"
        print(f"{r['thuat_toan']:<{w}}  {r['du_lieu']:<20} {r['chi_so']:<46} {r['gia_tri']:>10.3g}  {mark}  {r['ghi_chu']}")
    print("\nTổng:", sum(r["dat"] for r in rows), "/", len(rows), "đạt")
    if args.json:
        with open(args.json, "w", encoding="utf-8") as f:
            json.dump(rows, f, ensure_ascii=False, indent=1)
    return 0 if all(r["dat"] for r in rows) else 1


if __name__ == "__main__":
    sys.exit(main())
