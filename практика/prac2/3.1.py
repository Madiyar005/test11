import numpy as np
temperature = np.random.randint(15, 30, size=(2, 7))
print(temperature)

weekly_avg = np.mean(temperature,dtype=int, axis=1)

print("\nСредняя температура по неделям:")
print("1-я неделя:", weekly_avg[0])
print("2-я неделя:", weekly_avg[1])

daily_avg = np.mean(temperature, dtype=int, axis=0)

print("\nСредняя температура по дням недели:")
print(daily_avg)

hot_days = temperature[temperature > 25]
print("\nДни, когда температура > 25°C:\n", hot_days)