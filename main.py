from ClassQueue import Queue, QueueWithPriority, QueueError
from users import UsersList, UserError


# 1
print('\n#1\n')


def queue_management(queue, choice):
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
        queue.show()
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
            '\n\tq - Остановка программы\n: '
        ).strip().lower()

        if user_choice == 'q':
            print('Программа завершена')
            break

        queue_management(q1, user_choice)


# 2
print('\n#2\n')


def queue_with_priority_management(queue, choice):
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
            '\n\tq - Остановка программы\n: '
        ).strip().lower()

        if user_choice_2 == 'q':
            print('Программа завершена')
            break

        queue_with_priority_management(qp1, user_choice_2)



# 3

print('\n#3\n')


def user_management(users, choice):
    if choice == '1':
        login = input('Введите логин нового пользователя: ')
        password = input('Введите пароль: ')
        user = users.add_user(login, password)

        print(f'Пользователь {user.login} успешно добавлен')
    elif choice == '2':
        login = input('Введите логин удаляемого пользователя: ')
        user = users.remove_user(login)

        if user:
            print(f'Пользователь {user.login} успешно удален')
    elif choice == '3':
        login = input('Введите логин: ')
        user = users.find_user(login)

        if user:
            print(f'Пользователь {user.login} существует')
        else:
            print(f'Пользователь {login} не найден')
    elif choice == '4':
        login = input('Введите логин: ')
        new_login = input('Введите новый логин: ')
        users.change_login(login, new_login)

        print('Логин успешно изменен')
    elif choice == '5':
        login = input('Введите логин: ')
        password = input('Введите текущий пароль: ')
        new_password = input('Введите новый пароль: ')
        users.change_password(login, password, new_password)

        print('Пароль успешно изменен')
    else:
        print('Неизвестная команда')


if __name__ == '__main__':
    ul1 = UsersList()

    while True:
        user_choice_3 = input(
            'Выберите действие:'
            '\n\t1 - Добавить нового пользователя'
            '\n\t2 - Удалить существующего пользователя'
            '\n\t3 - Проверить существует ли пользователь'
            '\n\t4 - Изменить логин существующего пользователя'
            '\n\t5 - Изменить пароль существующего пользователя'
            '\n\tq - Остановка программы\n: '
        ).strip().lower()

        if user_choice_3 == 'q':
            print('Программа завершена')
            break

        try:
            user_management(ul1, user_choice_3)
        except ValueError as err:
            print(err)
        except UserError as err:
            print(f'{type(err).__name__}: {err}')
