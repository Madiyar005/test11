import numpy as np

arr1 = np.array([1, 5, 9, 3, 7])
summa   = np.sum(arr1)         
average = np.mean(arr1)         
median  = np.median(arr1)       
std_dev = np.std(arr1)          
max_val = np.max(arr1)          

print("Сумма:", summa)
print("Среднее:", average)
print("Медиана:", median)
print("Стандартное отклонение:", std_dev)
print("Максимум:", max_val)

arr1_mult = arr1 * 3
print(arr1_mult)

result = arr1 > 50 
print(result)