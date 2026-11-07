import numpy as np


def ask_int(message):
    try:
        user_input = int(input(message))
    except ValueError:
        print('Ошибка. Введите целое число')
        return ask_int(message)
    return user_input


def set_dimension():
    a = ask_int('Введите количество строк: ')
    if a < 1:
        raise ValueError('Количество строк должно быть >= 1')
    b = ask_int('Введите количество столбцов: ')
    if b < 1:
        raise ValueError('Количество столбцов должно быть >= 1')
    print(f'Задан размер массива:\n'
          f'{a, b}')
    return a, b

