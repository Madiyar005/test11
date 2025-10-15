import numpy as np
arr2 = np.zeros((4, 5), dtype=int)  
second_row = arr2[1]        
third_col = arr2[:, 2]
print(arr2)
print('Вторая строка:', second_row)
print('Третий столбец:', third_col)
