import numpy as np
data = np.arange(12).reshape(3, 4)
print("Исходный массив:\n", data)

greater_than_5 = data[data > 5]
print("\nЧисла > 5:", greater_than_5)

data[data < 3] = 0
print("\nМассив после замены (элементи который меньше из 3 на 0):\n", data)
