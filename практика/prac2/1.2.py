import numpy as np
data = (1 + 100) * np.random.random_sample((10,))
arr1 = np.array(data)
arr2 = np.zeros((4, 5), dtype=int) 
arr3 = np.arange(5, 25) 
for name, arr in [('arr1', arr1), ('arr2', arr2), ('arr3', arr3)]:
    print(f'{name}:')
    print('  размер (size):', arr.size)
    print('  форма (shape):', arr.shape)
    print('  тип данных (dtype):', arr.dtype)
    print('  количество измерений (ndim):', arr.ndim)