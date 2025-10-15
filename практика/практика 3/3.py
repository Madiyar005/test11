# --- ЧАСТЬ 3: Анализ данных о продажах ---
import pandas as pd
# 1. Загрузка данных
data = {
    'Product': ['Laptop', 'Mouse', 'Keyboard', 'Laptop', 'Mouse', 'Monitor'],
    'Category': ['Electronics', 'Accessories', 'Accessories', 'Electronics', 'Accessories', 'Electronics'],
    'Price': [1200, 25, 75, 1250, 30, 300],
    'Quantity': [2, 5, 3, 1, 4, 2],
    'Date': ['2023-01-01', '2023-01-02', '2023-01-03', '2023-01-04', '2023-01-05', '2023-01-06']
}
sales_data = pd.DataFrame(data)

print("Исходные данные о продажах:\n", sales_data, "\n")

# 2. Анализ данных
# Общая информация
print("Информация о DataFrame:")
sales_data.info()
print()

# Добавляем столбец Total_Price = Price * Quantity
sales_data['Total_Price'] = sales_data['Price'] * sales_data['Quantity']
print("DataFrame с добавленным столбцом Total_Price:\n", sales_data, "\n")

# Сгруппируем данные по категории и вычислим среднюю цену и общую сумму продаж
category_stats = sales_data.groupby('Category').agg({
    'Price': 'mean',
    'Total_Price': 'sum'
}).rename(columns={'Price': 'Average_Price', 'Total_Price': 'Total_Sales'})
print("Средняя цена и общая сумма продаж по категориям:\n", category_stats, "\n")

# Находим продукт с самой высокой выручкой
max_revenue = sales_data.loc[sales_data['Total_Price'].idxmax()]
print("Продукт с наибольшей выручкой:\n", max_revenue, "\n")

# Преобразуем столбец 'Date' в формат даты
sales_data['Date'] = pd.to_datetime(sales_data['Date'])

# Группируем по дате и ищем день с наибольшей выручкой
daily_sales = sales_data.groupby('Date')['Total_Price'].sum()
max_day = daily_sales.idxmax()
print("Общая выручка по дням:\n", daily_sales, "\n")
print(f"День с наибольшей выручкой: {max_day.date()} — {daily_sales[max_day]}.\n")