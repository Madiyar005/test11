#--------1.1.1.--------
import numpy as np

data = (1 + 100) * np.random.random_sample((10,))
#data2 = [21, 23, 45, 56, 78, 89, 12, 14, 15, 16]
arr = np.array(data)
arr = arr.astype(np.int64)
print(arr)
print(arr.shape)
print(arr.size)