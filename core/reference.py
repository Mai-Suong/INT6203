"""Cài đặt tham chiếu từ đầu (chỉ dùng NumPy/SciPy) cho các công thức trong báo cáo.

Mục đích: kiểm chứng rằng công thức viết trong tài liệu cho ra cùng kết quả với thư viện
scikit-learn / umap-learn mà ứng dụng sử dụng (xem tools/verify_formulas.py).
Ký hiệu theo tài liệu: n mẫu, p đặc trưng, k chiều đầu ra; X, Z, Y, S, W, H, B, K là ma trận.
"""
import numpy as np
from scipy.linalg import eigh
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import shortest_path
from scipy.spatial.distance import cdist


def zscore_ref(X):
    """z_ij = (x_ij - x̄_j) / s_j, với s_j là độ lệch chuẩn mẫu hiệu chỉnh (chia n - 1)."""
    X = np.asarray(X, float)
    return (X - X.mean(axis=0)) / X.std(axis=0, ddof=1)


def _sorted_eigh(A):
    """Trị riêng/vectơ riêng của ma trận đối xứng, sắp xếp giảm dần."""
    lam, V = eigh(A)
    order = np.argsort(lam)[::-1]
    return lam[order], V[:, order]


# ---------------------------------------------------------------- PCA
def pca_ref(Z, k):
    """S = ZᵀZ/(n-1); S v = λ v; Y = Z W với W gồm k vectơ riêng ứng với k trị riêng lớn nhất."""
    Z = np.asarray(Z, float)
    Z = Z - Z.mean(axis=0)
    n = Z.shape[0]
    S = Z.T @ Z / (n - 1)
    lam, V = _sorted_eigh(S)
    return Z @ V[:, :k], lam, S


# ---------------------------------------------------------------- LDA
def lda_ref(X, y, k):
    """J(W) = |WᵀS_B W| / |WᵀS_W W| cực đại ⇔ S_B v = λ S_W v (bài toán trị riêng suy rộng)."""
    X = np.asarray(X, float)
    y = np.asarray(y)
    p = X.shape[1]
    mean = X.mean(axis=0)
    S_W = np.zeros((p, p))
    S_B = np.zeros((p, p))
    for c in np.unique(y):
        Xc = X[y == c]
        mc = Xc.mean(axis=0)
        D = Xc - mc
        S_W += D.T @ D
        d = (mc - mean)[:, None]
        S_B += len(Xc) * (d @ d.T)
    lam, V = _sorted_eigh_general(S_B, S_W)
    return (X - mean) @ V[:, :k], lam, S_W, S_B


def _sorted_eigh_general(A, B):
    lam, V = eigh(A, B)
    order = np.argsort(lam)[::-1]
    return lam[order], V[:, order]


# ---------------------------------------------------------------- SVD
def svd_ref(Z, k):
    """Z = U Σ Vᵀ (Z đã định tâm); Y = Z V_k = U_k Σ_k; phương sai thành phần j = σ_j²/(n-1)."""
    Z = np.asarray(Z, float)
    Z = Z - Z.mean(axis=0)
    U, sigma, Vt = np.linalg.svd(Z, full_matrices=False)
    return Z @ Vt[:k].T, sigma


# ---------------------------------------------------------------- MDS cổ điển
def classical_mds_from_sqdist(D2, k):
    """B = -½ H Δ² H với H = I - (1/n)11ᵀ; Y = [√λ₁ q₁, …, √λ_k q_k]."""
    n = D2.shape[0]
    H = np.eye(n) - np.ones((n, n)) / n
    B = -0.5 * H @ D2 @ H
    lam, Q = _sorted_eigh(B)
    return Q[:, :k] * np.sqrt(np.maximum(lam[:k], 0.0)), lam


def mds_ref(X, k):
    return classical_mds_from_sqdist(cdist(X, X, "sqeuclidean"), k)


# ---------------------------------------------------------------- Isomap
def isomap_ref(X, K, k):
    """Đồ thị K-láng giềng → khoảng cách trắc địa D_G (Dijkstra) → MDS cổ điển trên D_G²."""
    X = np.asarray(X, float)
    n = len(X)
    D = cdist(X, X)
    nbr = np.argsort(D, axis=1)[:, 1:K + 1]
    A = np.zeros((n, n))
    rows = np.repeat(np.arange(n), K)
    A[rows, nbr.ravel()] = D[rows, nbr.ravel()]
    A = np.maximum(A, A.T)  # cạnh vô hướng: có cạnh nếu i là láng giềng của j hoặc ngược lại
    DG = shortest_path(csr_matrix(A), method="D", directed=False)
    if np.isinf(DG).any():
        raise ValueError("Đồ thị láng giềng không liên thông, hãy tăng K.")
    Y, lam = classical_mds_from_sqdist(DG ** 2, k)
    return Y, DG


# ---------------------------------------------------------------- LLE
def lle_ref(X, K, k, reg=1e-3):
    """Bước 1: K láng giềng. Bước 2: W cực tiểu hóa ‖x_i - Σ w_ij x_j‖² với Σ_j w_ij = 1.
    Bước 3: Y gồm các vectơ riêng ứng với trị riêng nhỏ nhất (bỏ trị riêng 0) của M = (I-W)ᵀ(I-W)."""
    X = np.asarray(X, float)
    n = len(X)
    nbr = np.argsort(cdist(X, X), axis=1)[:, 1:K + 1]
    W = np.zeros((n, n))
    for i in range(n):
        G = X[nbr[i]] - X[i]
        C = G @ G.T
        tr = np.trace(C)
        C = C + (reg * tr if tr > 0 else reg) * np.eye(K)  # chính quy hóa như scikit-learn
        w = np.linalg.solve(C, np.ones(K))
        W[i, nbr[i]] = w / w.sum()
    I = np.eye(n)
    M = (I - W).T @ (I - W)
    lam, V = eigh(M)  # tăng dần
    return V[:, 1:k + 1] * np.sqrt(n), lam[:k + 1]  # (1/n) YᵀY = I


# ---------------------------------------------------------------- Kernel PCA (RBF)
def kpca_ref(X, gamma, k):
    """K_ij = exp(-γ‖x_i-x_j‖²); K̃ = K - 1ₙK - K1ₙ + 1ₙK1ₙ; K̃ α = λ α với λ(αᵀα) = 1; y = K̃ α."""
    X = np.asarray(X, float)
    n = len(X)
    K = np.exp(-gamma * cdist(X, X, "sqeuclidean"))
    one = np.ones((n, n)) / n
    Kc = K - one @ K - K @ one + one @ K @ one
    lam, V = _sorted_eigh(Kc)
    alpha = V[:, :k] / np.sqrt(lam[:k])
    return Kc @ alpha, lam


# ---------------------------------------------------------------- t-SNE: các xác suất và hàm KL
def tsne_conditional_p(X, perplexity, tol=1e-10):
    """p_{j/i} = exp(-‖x_i-x_j‖²/2σ_i²) / Σ_{l≠i} exp(-‖x_i-x_l‖²/2σ_i²); σ_i chọn để perplexity = 2^{H} = đã cho."""
    D2 = cdist(X, X, "sqeuclidean")
    n = len(X)
    target = np.log(perplexity)
    P = np.zeros((n, n))
    for i in range(n):
        d = np.delete(D2[i], i)
        lo, hi, beta = 0.0, np.inf, 1.0
        for _ in range(300):
            e = np.exp(-(d - d.min()) * beta)
            s = e.sum()
            H = np.log(s) + beta * np.sum((d - d.min()) * e) / s
            diff = H - target
            if abs(diff) < tol:
                break
            if diff > 0:
                lo = beta
                beta = beta * 2 if np.isinf(hi) else (beta + hi) / 2
            else:
                hi = beta
                beta = beta / 2 if lo == 0 else (beta + lo) / 2
        P[i, np.arange(n) != i] = e / s
    return P


def tsne_kl_ref(X, Y, perplexity):
    """p_ij = (p_{j/i} + p_{i/j})/(2n); q_ij = (1+‖y_i-y_j‖²)⁻¹ / Σ_{l≠m}(1+‖y_l-y_m‖²)⁻¹; C = Σ_{i≠j} p_ij log(p_ij/q_ij)."""
    n = len(X)
    Pc = tsne_conditional_p(X, perplexity)
    P = (Pc + Pc.T) / (2 * n)
    num = 1.0 / (1.0 + cdist(Y, Y, "sqeuclidean"))
    np.fill_diagonal(num, 0.0)
    Q = num / num.sum()
    mask = ~np.eye(n, dtype=bool)
    return float(np.sum(P[mask] * np.log(P[mask] / Q[mask]))), P, Q


# ---------------------------------------------------------------- UMAP: đồ thị lân cận mờ
def umap_weights_ref(X, K, n_iter=64, tol=1e-5):
    """w_{j/i} = exp(-max(0, d_ij - ρ_i)/σ_i) trên K-1 láng giềng (không kể chính điểm i),
    ρ_i là khoảng cách tới láng giềng gần nhất, σ_i thỏa Σ_j w_{j/i} = log₂ K;
    trọng số đối xứng w_ij = w_{j/i} + w_{i/j} - w_{j/i} w_{i/j}. Trả về (w, ρ, σ).
    Giả định dữ liệu không có dòng trùng nhau (khi trùng, thứ tự láng giềng của điểm i không còn xác định)."""
    X = np.asarray(X, float)
    n = len(X)
    D = cdist(X, X)
    order = np.argsort(D, axis=1)[:, :K]  # cột 0 là chính điểm i
    target = np.log2(K)
    A = np.zeros((n, n))
    rhos = np.zeros(n)
    sigmas = np.zeros(n)
    for i in range(n):
        nb = order[i, 1:]
        d = D[i, nb]
        positive = d[d > 0]
        rho = positive[0] if len(positive) else 0.0
        lo, hi, mid = 0.0, np.inf, 1.0
        for _ in range(n_iter):
            psum = np.sum(np.exp(-np.maximum(d - rho, 0.0) / mid))
            if abs(psum - target) < tol:
                break
            if psum > target:
                hi = mid
                mid = (lo + hi) / 2
            else:
                lo = mid
                mid = mid * 2 if np.isinf(hi) else (lo + hi) / 2
        A[i, nb] = np.exp(-np.maximum(d - rho, 0.0) / mid)
        rhos[i], sigmas[i] = rho, mid
    return A + A.T - A * A.T, rhos, sigmas


def mds_stress_ref(X, Y):
    """Stress thô: Σ_{i<j} (‖y_i - y_j‖ - δ_ij)², δ_ij = ‖x_i - x_j‖."""
    iu = np.triu_indices(len(X), 1)
    return float(np.sum((cdist(Y, Y)[iu] - cdist(X, X)[iu]) ** 2))
