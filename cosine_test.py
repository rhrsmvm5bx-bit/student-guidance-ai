import numpy as np

A = np.array([2, 3])
B = np.array([4, 5])

dot_product = np.dot(A, B)

magnitude_A = np.linalg.norm(A)
magnitude_B = np.linalg.norm(B)

similarity = dot_product / (magnitude_A * magnitude_B)

print("Dot product:", dot_product)
print("Magnitude A:", magnitude_A)
print("Magnitude B:", magnitude_B)
print("Cosine similarity:", similarity)