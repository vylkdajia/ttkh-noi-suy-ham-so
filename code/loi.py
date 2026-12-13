"""Phần lõi: điểm Chebyshev và đa thức nội suy Lagrange.

Đọc kèm Holmes tr.187 (Lagrange, (5.29)–(5.30)) và tr.209–214 (ĐL 5.7, 5.10).
"""
import numpy as np


def chebyshev_points(a, b, n):
    """n điểm Chebyshev trên [a, b] theo (5.32)–(5.33).

    Sách dùng n+1 điểm cho đa thức bậc n; ở đây tham số n là SỐ ĐIỂM.
    z_i = cos((2i − 1)π / (2n)) là nghiệm của T_n(z) = cos(n·arccos z) trên [−1, 1]
    (ĐL 5.10), rồi đổi biến tuyến tính z ∈ [−1, 1] → x ∈ [a, b].
    """
    i = np.arange(1, n + 1)
    z = np.cos((2 * i - 1) * np.pi / (2 * n))
    return 0.5 * (a + b + (b - a) * z)


def lagrange_eval(x, y, xx):
    """Đa thức nội suy Lagrange p(xx) = Σ y_i ℓ_i(xx), ℓ_i = Π_{j≠i} (xx − x_j)/(x_i − x_j).

    Chi phí O(n²) phép tính cho MỖI điểm xx, nên với hàng trăm nút thì chậm.
    Khi đó thi_nghiem.py dùng scipy.interpolate.BarycentricInterpolator: cùng một
    đa thức nội suy (đa thức nội suy là duy nhất), chỉ khác cách tính.
    """
    x = np.asarray(x, float)
    xx = np.asarray(xx, float)
    p = np.zeros_like(xx)
    for i in range(len(x)):
        li = np.ones_like(xx)
        for j in range(len(x)):
            if j != i:
                li *= (xx - x[j]) / (x[i] - x[j])
        p += y[i] * li
    return p

