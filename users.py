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

    def find_user(self, login):
        login = self.validate_str(login)
        if not self.top:
            return None
        current = self.top
        while current:
            if current.login == login:
                return current
            current = current.next_user

        return None
