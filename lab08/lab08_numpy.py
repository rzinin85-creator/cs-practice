import numpy as np

# ============================================================
# Задание 1. Создание векторов и матриц
# ============================================================
hours = np.arange(0, 22, 3)          # числа от 0 до 21 с шагом 3
line = np.linspace(0, 1, 5)          # пять равноудалённых чисел от 0 до 1
zeros = np.zeros(6, dtype=int)       # вектор из шести нулей целого типа
unknown_table = np.full((2, 3), -1)  # матрица (2, 3), заполненная -1
identity = np.eye(3)                 # единичная матрица 3x3

print("=== Задание 1 ===")
print("hours:", hours)
print("shape:", hours.shape, "ndim:", hours.ndim,
      "size:", hours.size, "dtype:", hours.dtype)
print("line:", line)
print("zeros:", zeros)
print("unknown_table:\n", unknown_table)
print("identity:\n", identity)

# ============================================================
# Задание 2. Индексы и срезы в векторе
# ============================================================
print("\n=== Задание 2 ===")
print("третий элемент:", hours[2])
print("последний элемент:", hours[-1])
print("элементы с индексами 2–5:", hours[2:6])
print("каждый второй элемент:", hours[::2])
print("в обратном порядке:", hours[::-1])

# ============================================================
# Задание 3. Строки и столбцы таблицы
# ============================================================
temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("\n=== Задание 3 ===")
print("shape:", temperatures.shape)
print("ndim:", temperatures.ndim)
print("size:", temperatures.size)
print("вторая строка, третий столбец:", temperatures[1, 2])
print("первая строка:", temperatures[0])
print("последний столбец:", temperatures[:, -1])
print("первые две строки без первого столбца:\n", temperatures[:2, 1:])
central = temperatures[0:2, 1:3]
print("центральный фрагмент 2x2:\n", central, "shape:", central.shape)

# ============================================================
# Задание 4. Прямоугольные срезы
# ============================================================
matrix = np.arange(1, 26).reshape(5, 5)

print("\n=== Задание 4 ===")
print("matrix:\n", matrix)

first_three = matrix[:3]
print("\nпервые три строки:\n", first_three, "shape:", first_three.shape)

last_two = matrix[-2:]
print("\nпоследние две строки:\n", last_two, "shape:", last_two.shape)

first_two_cols = matrix[:, :2]
print("\nпервые два столбца:\n", first_two_cols, "shape:", first_two_cols.shape)

fragment = matrix[1:4, 2:5]
print("\nстроки 1–3, столбцы 2–4:\n", fragment, "shape:", fragment.shape)

corner = matrix[-2:, -2:]
print("\nправый нижний блок 2x2:\n", corner, "shape:", corner.shape)

# ============================================================
# Задание 5. Изменение массива с помощью срезов
# ============================================================
# Примеры из условия
vector = np.array([10, 20, 30, 40, 50])
vector[1:4] = 0

small_matrix = np.arange(1, 10).reshape(3, 3)
small_matrix[0, :] = -1
small_matrix[1:, 1:] = 9

# .copy() нужен, потому что срез/присваивание изменяет исходный массив
# (в отличие от списков, NumPy-массивы при присваивании не копируются).
# Если бы мы делали changed_hours = hours, то изменение затронуло бы hours.
changed_hours = hours.copy()
changed_hours[2:5] = 99          # индексы 2, 3, 4
changed_hours[1::2] = -1         # каждый второй, начиная с индекса 1

print("\n=== Задание 5 ===")
print("changed_hours:", changed_hours)
print("исходный hours:", hours)

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0         # вся вторая строка
changed_matrix[:, -1] = -1       # последний столбец
changed_matrix[1:4, 1:4] = 100   # центральный блок 3x3

print("\nchanged_matrix:\n", changed_matrix)
print("\nисходная matrix:\n", matrix)

# ============================================================
# Задание 6. Изменение формы
# ============================================================
numbers = np.arange(12)
table = numbers.reshape(3, 4)
transposed = table.T

print("\n=== Задание 6 ===")
print("numbers shape:", numbers.shape)
print("table shape:", table.shape)
print("transposed shape:", transposed.shape)
print("transposed:\n", transposed)

# reshape(3, 4) работает, т.к. 3*4 = 12 = числу элементов numbers.
# reshape(5, 3) вызовет ошибку, т.к. 5*3 = 15 != 12.

print("\nГотово!")
