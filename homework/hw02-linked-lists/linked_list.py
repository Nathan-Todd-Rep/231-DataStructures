#Nathan Todd
#CSC 231, section 001

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

    def __str__(self):
        return f"Node(data={self.data})"

class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0

    def is_empty(self):
        return self.size == 0

    def add(self, item):
        new_node = Node(item)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.size += 1

    def __iter__(self):
        current = self.head
        while current is not None:
            yield current
            current = current.next

    def append(self, item):
        new_node = Node(item)
        if self.is_empty():
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def pop(self, pos=None):
        if self.is_empty():
            raise IndexError("you can't pop from an empty list!")
        if pos is not None and not isinstance(pos, int):
            raise TypeError("please enter an integer")
        if pos is not None and (pos < 0 or pos >= self.size):
            raise IndexError("position out of range")

        if pos is None:
            pos = self.size - 1

        if pos == 0:
            data = self.head.data
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return data

        current = self.head
        for _ in range(pos - 1):
            current = current.next
        target = current.next
        data = target.data
        current.next = target.next
        if target.next is None:
            self.tail = current
        self.size -= 1
        return data

    def search(self, item):
        for node in self:
            if node.data == item:
                return True
        return False

    def remove(self, item):
        if self.head.data == item:
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            self.size -= 1
            return

        current = self.head
        while current.next is not None:
            if current.next.data == item:
                if current.next == self.tail:
                    self.tail = current
                current.next = current.next.next
                self.size -= 1
                return
            current = current.next

        raise ValueError(f"{item} is not in the list")


if __name__ == '__main__':
    from tests_ll import LLTests
    import sys
    suite = LLTests(sys.modules[__name__])
    suite.test_01_node_basic()
    suite.test_02_ll_init_is_empty()
    suite.test_03_add_basic()
    suite.test_04_append_basic()
    suite.test_05_append_to_empty()
    suite.test_06_iter_basic()
    suite.test_07_search()
    suite.test_08_remove_head_tail_middle()
    suite.test_09_remove_only_element_and_missing()
    suite.test_10_pop_default_and_indices()
    suite.test_11_pop_errors_and_types()