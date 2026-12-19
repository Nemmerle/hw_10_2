class UserError(Exception):
    pass


class UserExistError(UserError):
    pass


class UserNotFoundError(UserError):
    pass


class IncorrectPasswordError(UserError):
    pass


class UserNode:
    def __init__(self, login, password, next_user=None):
        self.login = login
        self.password = password
        self.next_user = next_user


class UsersList:
    def __init__(self):
        self.top = None

    @staticmethod
    def validate_str(value):
        if not isinstance(value, str):
            raise TypeError('Не является строкой')
        if not value.strip():
            raise ValueError('Пустое значение')
        return value.strip()

    @classmethod
    def validate_login(cls, login):
        return cls.validate_str(login).lower()

    def find_user(self, login):
        login = self.validate_login(login)
        if not self.top:
            return None
        current = self.top
        while current:
            if current.login == login:
                return current
            current = current.next_user

        return None

    def add_user(self, login, password):
        login = self.validate_login(login)
        password = self.validate_str(password)
        if self.find_user(login):
            raise UserExistError(f'Пользователь {login} уже существует')

        new_user = UserNode(login, password)
        if not self.top:
            self.top = new_user
        else:
            new_user.next_user = self.top
            self.top = new_user

    def change_login(self, current_login, new_login):
        current_login = self.validate_login(current_login)
        new_login = self.validate_login(new_login)

        if current_login == new_login:
            raise ValueError('Новый логин совпадает со старым')

        user = self.find_user(current_login)
        if not user:
            raise UserNotFoundError(f'Пользователь {current_login} не найден')

        if self.find_user(new_login):
            raise UserExistError(f'Пользователь {new_login} уже существует')

        user.login = new_login

    def change_password(self, login, current_password, new_password):
        login = self.validate_login(login)
        current_password = self.validate_str(current_password)
        new_password = self.validate_str(new_password)

        if current_password == new_password:
            raise ValueError('Новый пароль совпадает с текущим')

        user = self.find_user(login)
        if not user:
            raise UserNotFoundError(f'Пользователь {login} не найден')
        if user.password != current_password:
            raise IncorrectPasswordError('Неверный текущий пароль')

        user.password = new_password

    def remove_user(self, login):
        login = self.validate_login(login)

        current = self.top
        if not current:
            raise UserNotFoundError('Список пользователей пуст')

        if current.login == login:
            self.top = current.next_user
            return current

        while current.next_user:
            _next = current.next_user
            if _next.login == login:
                current.next_user = _next.next_user
                return _next
            current = _next

        raise UserNotFoundError(f'Пользователь {login} не найден')
