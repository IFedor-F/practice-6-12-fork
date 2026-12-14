from random import randint


def del_lines_and_columns_with_min_num(array):
    '''Функция удаляет строку и столбец с минимальным элементом массива.'''
    lines_to_del = []
    columns_to_del = []
    min_number = min([min(array_line) for array_line in array])
    for line_num, array_line in enumerate(array):
        if min_number in array_line:
            lines_to_del.append(line_num)
            for column_num, element in enumerate(array_line):
                if element == min_number and column_num not in columns_to_del:
                    columns_to_del.append(column_num)
    lines_to_del.sort(reverse=True)
    columns_to_del.sort(reverse=True)
    for line_to_del in lines_to_del:
        del array[line_to_del]
    for line_num, array_line in enumerate(array):
        for column_to_del in columns_to_del:
            del array[line_num][column_to_del]
    while [] in array:
        array.remove([])
    return array


def print_unique_elements(array):
    '''Функция выводит все неповторяющиеся элементы массива.'''
    all_elements = []
    for array_line in array:
        all_elements.extend(array_line)
    unique_elements = set()
    for element in all_elements:
        if all_elements.count(element) == 1:
            unique_elements.add(element)
    print(*unique_elements)


def find_max_number(array):
    '''Функция выводит номер строки и столбца с максимальным элементом.'''
    max_number = max([max(array_line) for array_line in array])
    for line_num, array_line in enumerate(array):
        for column_num, element in enumerate(array_line):
            if element == max_number:
                print(f'Строка {line_num + 1}, столбец {column_num + 1}.')


def transpose(array):
    ''''Функция транспонирует массив и возвращает его.'''
    width = len(array[0])
    transposed_array = []
    for column_num in range(width):
        transposed_array_line = []
        for array_line in array:
            transposed_array_line.append(array_line[column_num])
        transposed_array.append(transposed_array_line)
    return transposed_array


def sort_columns(array):
    '''Функция упорядочивает по возрастанию элементы столбцов массива.'''
    sorted_transposed_array = []
    for transposed_array_line in transpose(array):
        sorted_transposed_array.append(sorted(transposed_array_line))
    return transpose(sorted_transposed_array)


def find_multiples_of_5(array):
    '''Функция выводит на экран элементы массива, кратные 5, и их индексы.'''
    for line_num, array_line in enumerate(array):
        for column_num, element in enumerate(array_line):
            if element % 5 == 0:
                print(f'Элемент {element}.')
                print(f'Строка {line_num + 1}, столбец {column_num + 1}.')


def functions(input_array):
    '''Функция, применяющая к массиву различные функции.'''
    if len(input_array) == 0:
        print('Массив не создан.')
        return input_array
    action = '0'
    print('Меню выполнения функций.')
    print('1. Вывести на экран элементы массива, кратные 5, и их индексы.')
    print('2. Упорядочить по возрастанию элементы каждого столбца массива.')
    print('3. Найти номер строки и столбца максимального элемента массива.')
    print('4. Найти все неповторяющиеся элементы массива.')
    print('5. Удалить строку и столбец с минимальным элементом массива.')
    print('6. Назад.')
    while action not in ('1', '2', '3', '4', '5', '6'):
        action = input()
    if action == '1':
        find_multiples_of_5(input_array)
    elif action == '2':
        input_array = sort_columns(input_array)
    elif action == '3':
        find_max_number(input_array)
    elif action == '4':
        print_unique_elements(input_array)
    elif action == '5':
        input_array = del_lines_and_columns_with_min_num(input_array)
    return input_array


def viewing(array):
    '''Функция просмотра массива.'''
    for array_line in array:
        str_array_line = f'{array_line[0]:<4}'
        for column_element in array_line[1:]:
            str_array_line += f' {column_element:<4}'
        print(str_array_line)


def array_creation(height, width, input_array):
    '''Функция создания массива с возможностью выбора способа создания.'''
    if height == 0 or width == 0:
        print('Не задан размер массива.')
        return input_array
    action = '0'
    print('Меню создания массива.')
    print('1. Ввести все элементы вручную.')
    print('2. Заполнить массив автоматически.')
    print('3. Назад.')
    while action not in ('1', '2', '3'):
        action = input()
    if action == '1':
        input_array = array_creation_by_user(height, width)
    elif action == '2':
        input_array = array_creation_by_comp(height, width)
    return input_array


def array_creation_by_comp(height, width):
    '''Функция создаёт, заполняет и возвращает массив.'''
    array = []
    for _ in range(height):
        array_row = [randint(0, 100) for _ in range(width)]
        array.append(array_row)
    return array


def array_creation_by_user(height, width):
    '''Функция создаёт и возвращает массив, который заполняет человек.'''
    array = []
    for line in range(height):
        array_row = []
        for column in range(width):
            print(f'Введите элемент строки {line + 1} столбца {column + 1}.')
            input_data = ''
            while not is_int(input_data):
                input_data = input()
            array_row.append(int(input_data))
        array.append(array_row)
    return array


def size_entry():
    '''Функция введения размера массива.'''
    print('Введите ширину массива.')
    input_data = ''
    while not is_natural_num(input_data):
        input_data = input()
    width = int(input_data)
    print('Введите высоту массива.')
    input_data = ''
    while not is_natural_num(input_data):
        input_data = input()
    height = int(input_data)
    return width, height


def is_natural_num(number_to_check):
    '''Проверка, что строка number_to_check - натуральное число.'''
    if is_int(number_to_check):
        if int(number_to_check) > 0:
            return True
    return False


def is_int(number_to_check):
    '''Проверка, что строку number_to_check можно преобразовать в int.'''
    try:
        number = int(number_to_check)
        return True
    except OverflowError:
        return False
    except ValueError:
        return False


def main():
    width = 0
    height = 0
    array = []
    while True:
        action = '0'
        print('Меню')
        print('1. Ввод размера массива.')
        print('2. Создание массива.')
        print('3. Просмотр созданного массива.')
        print('4. Выполнение функций.')
        print('5. Выход.')
        while action not in ('1', '2', '3', '4', '5'):
            action = input()
        if action == '1':
            width, height = size_entry()
        elif action == '2':
            array = array_creation(height, width, array)
        elif action == '3':
            viewing(array)
        elif action == '4':
            array = functions(array)
        else:
            break
    print('Выполнение программы завершено.')

if __name__ == "__main__":
    main()
