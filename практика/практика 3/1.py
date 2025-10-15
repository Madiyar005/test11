import pandas as pd
import numpy as np

# 1. Создание структур данных
# Создаём Series из списка случайных чисел с индексами a, b, c, d
s1 = pd.Series(np.random.rand(4), index=['a', 'b', 'c', 'd'])
print("Series s1:\n", s1, "\n")

# Создаём DataFrame df1 из словаря
data1 = {'Name': ['Abylai', 'Maryiam', 'Ulan'], 'Age': [25, 30, 35]}
df1 = pd.DataFrame(data1)
print("DataFrame df1:\n", df1, "\n")

# Создаём DataFrame df2 из двумерного массива NumPy
array_data = np.array([[1, 2, 3], [4, 5, 6]])
df2 = pd.DataFrame(array_data, columns=['Col1', 'Col2', 'Col3'])
print("DataFrame df2:\n", df2, "\n")

# 2. Просмотр данных
print("Первые 3 строки df1:\n", df1.head(3), "\n")
print("Последние 2 строки df1:\n", df1.tail(2), "\n")
print("Информация о df1:")
df1.info()
print("\nСтатистическое описание df1:\n", df1.describe(), "\n")

# 3. Индексация и выборка
# Один столбец
print("Столбец 'Name':\n", df1['Name'], "\n")
# Несколько столбцов
print("Столбцы 'Name' и 'Age':\n", df1[['Name', 'Age']], "\n")
# Используем .loc для выбора строки по имени
print("Строка для 'Maria' (по .loc):\n", df1.loc[df1['Name'] == 'Maria'], "\n")
# Используем .iloc для выбора по позиции: вторая строка, первый столбец
print("Вторая строка, первый столбец (.iloc):", df1.iloc[1, 0], "\n")
# Булева индексация: выбираем всех, кто старше 28 лет
print("Люди старше 28 лет:\n", df1[df1['Age'] > 28], "\n")