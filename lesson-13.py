import numpy as np

print("========== NUMPY TASKS ==========\n")

# 1. Vector 10 dan 49 gacha
v1 = np.arange(10, 50)
print("1) Vector 10-49:\n", v1, "\n")

# 2. 3x3 matrix 0 dan 8 gacha
m1 = np.arange(9).reshape(3, 3)
print("2) 3x3 Matrix 0-8:\n", m1, "\n")

# 3. 3x3 Identity matrix
identity = np.eye(3)
print("3) Identity Matrix:\n", identity, "\n")

# 4. 3x3x3 random array
rand_3d = np.random.random((3, 3, 3))
print("4) 3x3x3 Random Array:\n", rand_3d, "\n")

# 5. 10x10 random array, min va max
rand_10 = np.random.random((10, 10))
print("5) Min:", rand_10.min(), "Max:", rand_10.max(), "\n")

# 6. 30 o'lchamli random vector, mean
rand_vec = np.random.random(30)
print("6) Mean:", rand_vec.mean(), "\n")

# 7. 5x5 random matrix normalization
m2 = np.random.random((5, 5))
normalized = (m2 - m2.min()) / (m2.max() - m2.min())
print("7) Normalized Matrix:\n", normalized, "\n")

# 8. 5x3 * 3x2 matrix multiplication
A = np.random.random((5, 3))
B = np.random.random((3, 2))
product1 = np.dot(A, B)
print("8) 5x3 * 3x2 Result:\n", product1, "\n")

# 9. Ikki 3x3 matrix dot product
M1 = np.random.random((3, 3))
M2 = np.random.random((3, 3))
dot_product = np.dot(M1, M2)
print("9) 3x3 Dot Product:\n", dot_product, "\n")

# 10. 4x4 matrix transpose
M3 = np.random.random((4, 4))
print("10) Transpose:\n", M3.T, "\n")

# 11. 3x3 determinant
M4 = np.random.random((3, 3))
det = np.linalg.det(M4)
print("11) Determinant:", det, "\n")

# 12. A(3x4) va B(4x3) matrix product
A2 = np.random.random((3, 4))
B2 = np.random.random((4, 3))
product2 = np.dot(A2, B2)
print("12) A(3x4) * B(4x3):\n", product2, "\n")

# 13. 3x3 matrix * 3x1 vector
M5 = np.random.random((3, 3))
vec_col = np.random.random((3, 1))
mv_product = np.dot(M5, vec_col)
print("13) Matrix-Vector Product:\n", mv_product, "\n")

# 14. Ax = b linear system
A3 = np.random.random((3, 3))
b = np.random.random((3, 1))
x = np.linalg.solve(A3, b)
print("14) Solution x:\n", x, "\n")

# 15. 5x5 matrix row-wise va column-wise sum
M6 = np.random.random((5, 5))
row_sum = M6.sum(axis=1)
col_sum = M6.sum(axis=0)
print("15) Row-wise sum:\n", row_sum)
print("Column-wise sum:\n", col_sum)