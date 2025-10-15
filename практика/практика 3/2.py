# --- ЧАСТЬ 2: Предварительная обработка данных ---
import pandas as pd
import numpy as np
# 1. Работа с пропущенными значениями
data = {
    'A': [1, 2, np.nan, 4],
    'B': [5, np.nan, 7, 8],
    'C': [9, 10, 11, np.nan]
}
df_clean = pd.DataFrame(data)
print("Исходный DataFrame с пропусками:\n", df_clean, "\n")

# Количество пропущенных значений в каждом столбце
print("Количество пропущенных значений:\n", df_clean.isna().sum(), "\n")

# Удаляем строки, где есть хотя бы одно пропущенное значение
df_no_na = df_clean.dropna()
print("После удаления строк с пропущенными значениями:\n", df_no_na, "\n")

# Заполняем пропущенные значения в столбце 'B' средним значением
mean_b = df_clean['B'].mean()
df_filled = df_clean.copy()
df_filled['B'] = df_filled['B'].fillna(mean_b)
print("После заполнения пропусков в 'B' средним значением:\n", df_filled, "\n")

# 2. Работа с дубликатами
data_dup = {
    'Name': ['Алихан', 'Меруерт', 'Ернар', 'Меруерт'],
    'Age': [25, 30, 35, 30]
}
df_dup = pd.DataFrame(data_dup)
print("DataFrame с дубликатами:\n", df_dup, "\n")

# Поиск дубликатов
duplicates = df_dup[df_dup.duplicated()]
print("Найденные дубликаты:\n", duplicates, "\n")

# Удаляем дубликаты
df_no_dup = df_dup.drop_duplicates()
print("После удаления дубликатов:\n", df_no_dup, "\n")

# 3. Изменение типов данных
data_types = {'Number_as_String': ['100', '200', '300']}
df_types = pd.DataFrame(data_types)
print("До преобразования типов:\n", df_types.info(), "\n")

# Преобразуем тип данных в int
df_types['Number_as_String'] = df_types['Number_as_String'].astype(int)
print("После преобразования в int:\n", df_types.info(), "\n")