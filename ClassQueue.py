from collections import deque


class QueueFullError(Exception):
    pass


class Queue:
    def __init__(self, queue: list = None, max_length=None):
        if not queue:
            self.__queue = deque(maxlen=max_length)
        else:
            for el in queue:
                self.validate_element(el)
            self.__queue = deque(queue, max_length)

    @staticmethod
    def validate_element(el):
        if not isinstance(el, str):
            raise TypeError('Значение может быть только символом')
        return el

    @property
    def queue(self):
        return self.__queue

    def is_empty(self):
        return len(self.queue) == 0

    def is_full(self):
        return len(self.queue) == self.queue.maxlen

    def enqueue(self, data):
        if self.is_full():
            raise QueueFullError('Очередь заполнена, добавление невозможно')
        self.queue.append(self.validate_element(data))

    def dequeue(self):
        if self.is_empty():
            return None
        return self.queue.popleft()

    def show(self):
        if not self.is_empty():
            print(self.queue)


