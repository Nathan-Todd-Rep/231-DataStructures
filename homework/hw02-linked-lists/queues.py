#Nathan Todd
#CSC-231 section 001

from doubly_linked_list import DoublyLinkedList


class QueuePythonList:
    def __init__(self):
        self._data = []

    def enqueue(self, item):
        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            return None
        return self._data.pop(0)

    def is_empty(self):
        return len(self._data) == 0

    def __len__(self):
        return len(self._data)


class QueueLinkedList:
    def __init__(self):
        self._data = DoublyLinkedList()

    def enqueue(self, item):

        self._data.append(item)

    def dequeue(self):
        if self.is_empty():
            return None

        return self._data.pop(0)

    def is_empty(self):
        return self._data.is_empty()

    def __len__(self):
        return self._data.size

if __name__ == '__main__':

    from tests_queue import QueueTests
    import sys

    print("===== Testing QueuePythonList =====")
    suite = QueueTests(sys.modules[__name__], "QueuePythonList")
    suite.test_01_constructor()
    suite.test_02_enqueue_dequeue()
    suite.test_03_dequeue_empty()
    suite.test_04_is_empty()
    suite.test_05__len__()

    print("\n===== Testing QueueLinkedList =====")
    suite = QueueTests(sys.modules[__name__], "QueueLinkedList")
    suite.test_01_constructor()
    suite.test_02_enqueue_dequeue()
    suite.test_03_dequeue_empty()
    suite.test_04_is_empty()
    suite.test_05__len__()
