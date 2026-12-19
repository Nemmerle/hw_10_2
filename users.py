class UserNode:
    def __init__(self, login, password, next_user=None):
        self.login = login
        self.password = password
        self.next_user = next_user
