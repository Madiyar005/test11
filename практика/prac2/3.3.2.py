import numpy as np
import matplotlib.pyplot as plt
temperatures = np.random.randint(15, 30, size=(2, 7))
days = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс']
plt.figure(figsize=(8,4))
plt.plot(days, temperatures[0], marker='o', color='blue')
plt.title("Температура 1-й недели")
plt.xlabel("День недели")
plt.ylabel("Температура (°C)")
plt.grid(True)
plt.show()
plt.figure(figsize=(8,4))
plt.plot(days, temperatures[1], marker='s', color='red')
plt.title("Температура 2-й недели")
plt.xlabel("День недели")
plt.ylabel("Температура (°C)")
plt.grid(True)
plt.show()
