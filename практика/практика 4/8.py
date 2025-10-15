import numpy as np

# --- 1. Данные ---
X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
Y = np.array([[0], [1], [1], [0]])

# --- 2. Функции активации ---
def sigmoid(x):
    # Сигмоида преобразует чистое входное значение в вероятность от 0 до 1.
    return 1 / (1 + np.exp(-x))

def sigmoid_derivative(x):
    # Производная сигмоиды необходима для Обратного Распространения Ошибки.
    return x * (1 - x)

# --- 3. Класс  Многослойный Перцептрон  для XOR ---
class XOR_MLP:
    def __init__(self, input_size=2, hidden_size=4, output_size=1, learning_rate=0.5):
        self.lr = learning_rate
        # Инициализация весов случайными значениями
        self.W1 = np.random.uniform(size=(input_size, hidden_size))
        self.B1 = np.zeros((1, hidden_size))
        self.W2 = np.random.uniform(size=(hidden_size, output_size))
        self.B2 = np.zeros((1, output_size))

    # Прямое распространение (Forward Pass)
    def forward(self, X):
        # Скрытый слой
        self.Z1 = np.dot(X, self.W1) + self.B1
        self.A1 = sigmoid(self.Z1) # Активация
        # Выходной слой
        self.Z2 = np.dot(self.A1, self.W2) + self.B2
        self.A2 = sigmoid(self.Z2) # Предсказание
        return self.A2

    # Обратное распространение (Backpropagation)
    def backward(self, X, Y, output):
        # 1. Ошибка на выходе (d_output)
        error = Y - output 
        d_output = error * sigmoid_derivative(output) 
        
        # 2. Обновление весов W2 и B2
        d_W2 = np.dot(self.A1.T, d_output) 
        d_B2 = np.sum(d_output, axis=0, keepdims=True)

        # 3. Распространение ошибки обратно на скрытый слой (d_hidden)
        error_hidden = np.dot(d_output, self.W2.T)
        d_hidden = error_hidden * sigmoid_derivative(self.A1) 

        # 4. Обновление весов W1 и B1
        d_W1 = np.dot(X.T, d_hidden)
        d_B1 = np.sum(d_hidden, axis=0, keepdims=True)

        # Применение изменений (корректировка весов)
        self.W1 += self.lr * d_W1
        self.B1 += self.lr * d_B1
        self.W2 += self.lr * d_W2
        self.B2 += self.lr * d_B2

    # Тренировка
    def train(self, X, Y, epochs):
        for epoch in range(epochs):
            output = self.forward(X)
            self.backward(X, Y, output)
            mse = np.mean(np.square(Y - output))

            # Демонстрация процесса обучения 
            if (epoch + 1) % 5000 == 0:
                print(f"Эпоха {epoch+1:5d}, Ошибка (MSE): {mse:.6f}")
                print(f"  Начальные веса W1:\n{self.W1}\n") # Пример изменения весов
        
    # Тестирование
    def predict(self, X):
        # Используем округление, чтобы получить бинарный выход (0 или 1)
        return np.round(self.forward(X))

# --- 4. Запуск и демонстрация ---
np.random.seed(42)
mlp = XOR_MLP(learning_rate=0.5)
epochs = 20000

print(f"--- Начало обучения (Скорость обучения: {mlp.lr}) ---")
print(f"Начальные веса W1 (пример):\n{mlp.W1}\n")

mlp.train(X, Y, epochs)

print("\n--- Оценка успешности (Тестирование) ---")
predictions = mlp.predict(X)

for input_data, expected, actual in zip(X, Y, predictions):
    # Демонстрация предсказаний
    print(f"Вход: {input_data}, Ожидаемый: {expected[0]}, Предсказание: {int(actual[0])}")

accuracy = np.mean(predictions == Y)
print(f"\nОбщая точность: {accuracy * 100:.2f}%")