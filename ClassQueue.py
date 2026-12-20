from collections import deque


class QueueError(Exception):
    pass


class QueueEmptyError(QueueError):
    pass


class QueueFullError(QueueError):
    pass


class Queue:

    def __init__(self, queue: list | tuple | None = None, max_length: int | None = None):
        if not queue:
            self.__queue = deque(maxlen=max_length)
        else:
            for el in queue:
                self.validate_element(el)
            self.__queue = deque(queue, max_length)

    @staticmethod
    def validate_element(el: str):
        if not isinstance(el, str):
            raise TypeError('Значение может быть только символом')
        if not el.strip():
            raise ValueError('Пустое значение')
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
        if self.is_empty():
            print('Очередь пуста')
        else:
            print(self.queue)


class QueueWithPriority(Queue):

    @staticmethod
    def validate_element(el: list | tuple):
        if not isinstance(el, (list, tuple)):
            raise TypeError('Элемент может быть только списком или кортежем')
        if len(el) != 2:
            raise ValueError('Элемент должен содержать только приоритет и значение')

        priority = el[0]
        if not isinstance(priority, int) or isinstance(priority, bool):
            raise TypeError('Приоритет может быть только целым числом')
        if not 0 <= priority <= 10:
            raise ValueError('Приоритет может быть только в границах от 0 до 10')

        value = el[1]
        if not isinstance(value, str):
            raise TypeError('Значение может быть только символом')
        if not value.strip():
            raise ValueError('Пустое значение')

        return el

    def insert_with_priority(self, priority: int, data: str):
        el = [priority, data]
        super().enqueue(el)

    def get_highest_element_index(self):
        if self.is_empty():
            raise QueueEmptyError('Очередь пуста')
        max_priority = 0
        el_idx = 0

        for idx, el in enumerate(self.queue):
            priority = el[0]
            if priority == 10:
                return idx
            elif priority > max_priority:
                max_priority = priority
                el_idx = idx

        return el_idx

    def pull_highest_priority(self):
        idx = self.get_highest_element_index()
        element = self.queue[idx]
        del self.queue[idx]
        return element

    def peek(self):
        idx = self.get_highest_element_index()
        return self.queue[idx]

    def show(self):
        if self.is_empty():
            print('Очередь пуста')
        else:
            for priority, value in self.queue:
                print(f'{priority} - {value}')
