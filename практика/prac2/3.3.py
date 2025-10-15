import numpy as np
import matplotlib.pyplot as plt
temperatures = np.random.randint(15, 30, size=(2, 7))
print("Температуры:\n", temperatures)
days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
plt.figure(figsize=(10,5))
plt.plot(days, temperatures[0], marker='o', label='1-я неделя')
plt.plot(days, temperatures[1], marker='s', label='2-я неделя')
plt.title("Изменение температуры за две недели")
plt.xlabel("День недели")
plt.ylabel("Температура (°C)")
plt.legend()
plt.grid(True)

plt.show()
