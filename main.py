from ClassQueue import Queue, QueueWithPriority, QueueError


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
        value = input('Введите значение: ')
        try:
            queue.enqueue(value)
        except ValueError as err:
            print(err)
        except QueueError as err:
            print(f'{type(err).__name__} - {err}')
        else:
            print(f'{value} успешно добавлено')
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
print('\n#2\n')


def main_queue_with_priority(queue, choice):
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
        try:
            value = input('Введите значение: ')
            priority = int(input('Введите приоритет в от 0 до 10, где 10 - наивысший приоритет: '))
            queue.insert_with_priority(priority, value)
        except ValueError as err:
            print(err)
        except QueueError as err:
            print(f'{type(err).__name__} - {err}')
        else:
            print(f'{value}, с приоритетом {priority} успешно добавлено')
    elif choice == '4':
        try:
            queue.pull_highest_priority()
        except QueueError as err:
            print(f'{type(err).__name__} - {err}')
        else:
            print('Удаление успешно завершено')
    elif choice == '5':
        try:
            el = queue.peek()
        except QueueError as err:
            print(f'{type(err).__name__} - {err}')
        else:
            print(f'Элемент с наивысшим приоритет в очереди: {el[0]} - {el[1]}')
    elif choice == '6':
        queue.show()
    else:
        print('Неизвестная команда')


if __name__ == '__main__':
    qp1 = QueueWithPriority()
    while True:
        user_choice_2 = input(
            'Выберите действие:'
            '\n\t1 - Проверка очереди на пустоту'
            '\n\t2 - Проверка очереди на заполнение'
            '\n\t3 - Добавление элемента с приоритетом в очередь'
            '\n\t4 - Удаление элемента с самым высоким приоритетом из очереди'
            '\n\t5 - Отображение элемента с самым высоким приоритетом'
            '\n\t6 - Отображение всех элементов'
            '\n\texit - Остановка программы\n: '
        ).strip().lower()

        if user_choice_2 == 'exit':
            print('Программа завершена')
            break
        elif user_choice_2 in ['1', '2', '3', '4', '5', '6']:
            main_queue_with_priority(qp1, user_choice_2)
        else:
            print('Неизвестная команда')
