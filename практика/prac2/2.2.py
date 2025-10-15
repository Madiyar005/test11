import numpy as np
matrix_A = np.random.rand(3, 3)
matrix_B = np.random.rand(3, 3)
matrix_C = matrix_A + matrix_B

print("matrix_A:\n", matrix_A)
print("matrix_B:\n", matrix_B)
print("matrix_C = A + B:\n", matrix_C)

matrix_D = np.dot(matrix_A, matrix_B)

print("matrix_D = A * B:\n", matrix_D)

matrix_A_T = matrix_A.T 
print("Исходная матрица A:\n", matrix_A)
print("Транспонированная A^T:\n", matrix_A_T)