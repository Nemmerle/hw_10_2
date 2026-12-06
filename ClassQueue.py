from collections import deque


class Queue:
    def __init__(self, queue: list = None, max_length=None):
        if not queue:
            self.__queue = deque(maxlen=max_length)
        else:
            for el in queue:
                self.validate_string(el)
            self.__queue = deque(queue, max_length)

    @staticmethod
    def validate_string(value):
        if not isinstance(value, str):
            raise TypeError('Значение может быть только символом')
        return value

    @property
    def queue(self):
        return self.__queue

    def is_empty(self):
        if not len(self.queue):
            return True
        return False

    def is_full(self):
        if self.queue.maxlen is None:
            return False
        return len(self.queue) == self.queue.maxlen

    def enqueue(self, data):
        if not self.is_full():
            self.queue.append(self.validate_string(data))

    def dequeue(self):
        if self.is_empty():
            return None
        return self.queue.popleft()

    def show(self):
        if not self.is_empty():
            print(self.queue)


