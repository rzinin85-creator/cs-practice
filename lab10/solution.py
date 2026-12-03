import numpy as np


def make_table(rows, columns):
    """Таблица формы (rows, columns) из чисел 0,1,2,... по порядку."""
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    """Прямоугольный срез: строки [row_start:row_stop], столбцы [column_start:column_stop]."""
    arr = np.array(matrix)
    return arr[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    """Копия матрицы, где указанный срез заменён на value."""
    arr = np.array(matrix).copy()
    arr[row_start:row_stop, column_start:column_stop] = value
    return arr.tolist()


def matrix_vector_product(matrix, vector):
    """matrix @ vector."""
    return (np.array(matrix) @ np.array(vector)).tolist()


def matrix_multiply(left, right):
    """left @ right."""
    return (np.array(left) @ np.array(right)).tolist()


def transpose_matrix(matrix):
    """Транспонирование через .T."""
    return np.array(matrix).T.tolist()


def solve_system(matrix, vector):
    """Решает matrix @ x = vector, округляет до 6 знаков."""
    x = np.linalg.solve(np.array(matrix), np.array(vector))
    return np.round(x, 6).tolist()


def tensor_channel_mean(tensor):
    """Среднее по последней оси (axis=-1)."""
    return np.array(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    """Евклидово расстояние через np.linalg.norm, округлённое до 6 знаков."""
    return round(float(np.linalg.norm(np.array(first) - np.array(second))), 6)

#очень круто
