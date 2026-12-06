from ClassQueue import Queue


# 1

def main_queue(queue, choice):
    if choice == '1':
        if queue.is_empty():
            print('Очередь пуста')
        else:
            print('Очередь содержит значения')
    elif choice == '2':
        if queue.is_full():
            print('Очередь заполнена')
        else:
            print('Место еще есть')
    elif choice == '3':
        if not queue.is_full():
            value = input('Введите значение: ')
            try:
                queue.enqueue(value)
            except TypeError as err:
                print(err)
            else:
                print(f'{value} успешно добавлено')
        else:
            print('Очередь заполнена, добавление невозможно')
    elif choice == '4':
        if not queue.is_empty():
            value = queue.dequeue()
            print(f'Удалено значение: {value}')
        else:
            print('Удаление невозможно, очередь пуста')
    elif choice == '5':
        if not queue.is_empty():
            queue.show()
        else:
            print('Очередь пуста')
    else:
        print('Неизвестная команда')


if __name__ == '__main__':
    q1 = Queue(max_length=2)
    while True:
        user_choice = input(
            'Выберите действие:'
            '\n\t1 - Проверка очереди на пустоту'
            '\n\t2 - Проверка очереди на заполнение'
            '\n\t3 - Добавление элемента в очередь'
            '\n\t4 - Удаление элемента из очереди'
            '\n\t5 - Отображение всех элементов'
            '\n\texit - Остановка программы\n: '
        ).strip().lower()

        if user_choice == 'exit':
            print('Программа завершена')
            break
        elif user_choice in ['1', '2', '3', '4', '5']:
            main_queue(q1, user_choice)
        else:
            print('Неизвестная команда')

# 2