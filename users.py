class UserError(Exception):
    pass


class UserExistError(UserError):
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
        return value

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
            raise UserExistError('Пользователь уже существует')

        new_user = UserNode(login, password)
        if not self.top:
            self.top = new_user
        else:
            new_user.next_user = self.top
            self.top = new_user
