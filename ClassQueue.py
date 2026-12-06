class Queue:
    def __init__(self, queue: list = None, limit=0):
        if not queue:
            self.__queue = []
        else:
            for el in queue:
                self.validate_string(el)
            self.__queue = queue
        self.__limit = self.validate_non_negative_int(limit)

    @staticmethod
    def validate_non_negative_int(value):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError('Значение может быть только целым числом')
        if value < 0:
            raise ValueError('Значение может быть только не отрицательным числом')
        return value

    @staticmethod
    def validate_string(value):
        if not isinstance(value, str):
            raise TypeError('Значение может быть только символом')
        return value

    @property
    def queue(self):
        return self.__queue

    @property
    def limit(self):
        return self.__limit

    def is_empty(self):
        if not len(self.queue):
            return True
        return False

    def is_full(self):
        if self.limit != 0:
            return len(self.queue) == self.limit
        return False

    def enqueue(self, data):
        if not self.is_full():
            self.queue.append(self.validate_string(data))

    def dequeue(self):
        if self.is_empty():
            return None
        return self.queue.pop(0)

    def show(self):
        if not self.is_empty():
            print(self.queue)


