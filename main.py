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


def create_by_element(a, b):
    array = np.zeros((a, b))
    for i in range(a):
        for j in range(b):
            array[i,j] = ask_int(f'a[{i + 1},{j + 1}] = ')

    print(f'Массив создан:\n'
          f'{array}')
    return array


def create_random(a, b):
    array = np.random.randint(101, size=(a, b))

    print(f'Массив создан:\n'
          f'{array}')
    return array


def view_array(array):
    print('Массив:')
    print(array)


def task_7(array):
    """Напечатать главную и побочную диагонали двумерного массива."""
    main_diag = np.diag(array)
    side_diag = np.diag(np.fliplr(array))
    print(f'Главная диагональ: {main_diag}\n'
          f'Побочная диагональ: {side_diag}')


def task_9(array):
    """Вычислить сумму элементов массива,
    расположенных выше главной диагонали."""
    return np.sum(np.triu(array, 1))


def task_26(array):
    """Найти минимальный элемент среди максимальных элементов
    строк двумерного массива целых чисел. Определить номер строки
    и столбца такого элемента."""
    max_row = np.max(array, axis=1)
    i = np.argmin(max_row)
    j = np.argmax(array[i])
    return int(i), int(j)


def task_29(array):
    """В двумерном массиве целых чисел заменить все элементы,
     меньшие суммы элементов первой строки на эту сумму."""
    array = np.copy(array)
    first_row_sum = array[0].sum()
    array[array < first_row_sum] = first_row_sum
    return array


def task_31(array):
    """Составьте программу вычисления суммы тех положительных
    элементов двумерного массива А, которые стоят в строках,
    не содержащих нулевых элементов."""
    row_sums = []
    for i, row in enumerate(array, 1):
        if 0 in row:
            continue
        row_sum = 0
        for number in row:
            if number > 0:
                row_sum += number
        row_sums.append([int(row_sum), i])
    return row_sums


def creation_menu(a, b):
    if (choice := input('1. Ввести массив вручную\n'
                        '2. Создать автоматически\n'
                        '0. Назад\n')) != '0':
        if choice == '1':
            return create_by_element(a, b)
        elif choice == '2':
            return create_random(a, b)
        else:
            print('Выберите корректный пункт')


def run_func(array, choice):
    if choice == '1':
        task_7(array)
    elif choice == '2':
        print(task_9(array))
    elif choice == '3':
        print(task_26(array))
    elif choice == '4':
        print(task_29(array))
    elif choice == '5':
        for summ, i in task_31(array):
            print(f'{i}-ая строка: {summ}')
    elif choice == '0':
        return None
    else:
        print('Выберите корректный пункт')


def main():
    while (user_input := input('Меню\n'
                               '1. Ввести размер массива\n'
                               '2. Создать массив\n'
                               '3. Просмотреть массив\n'
                               '4. Выполнить функцию\n'
                               '0. Выход\n')) != '0':
        try:
            ...
        except ValueError as e:
            print(e)


if __name__ == '__main__':
    main()
