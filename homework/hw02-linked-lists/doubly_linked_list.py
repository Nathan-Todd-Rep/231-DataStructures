#Nathan Todd
#CSC 231 section 001

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

    def __str__(self):
        return f"Node(data={self.data})"


class DoublyLinkedList:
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
            self.head.prev = new_node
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
            new_node.prev = self.tail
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
            data = self.tail.data
            if self.size == 1:
                self.head = None
                self.tail = None
            else:
                self.tail = self.tail.prev
                self.tail.next = None
            self.size -= 1
            return data


        if pos == 0:
            data = self.head.data
            if self.size == 1:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
                self.head.prev = None
            self.size -= 1
            return data

        current = self.head
        for _ in range(pos):
            current = current.next
        data = current.data
        current.prev.next = current.next
        if current.next is not None:
            current.next.prev = current.prev
        else:
            self.tail = current.prev
        self.size -= 1
        return data

    def search(self, item):
        for node in self:
            if node.data == item:
                return True
        return False

    def remove(self, item):
        if self.is_empty():
            raise ValueError(f"{item} is not in the list")

        current = self.head
        while current is not None:
            if current.data == item:
                if current.prev is not None:
                    current.prev.next = current.next
                else:
                    self.head = current.next
                if current.next is not None:
                    current.next.prev = current.prev
                else:
                    self.tail = current.prev
                self.size -= 1
                return
            current = current.next

        raise ValueError(f"{item} is not in the list")

if __name__ == '__main__': 

    from tests_ll import DLLTests
    import sys
    suite = DLLTests(sys.modules[__name__])
    suite.test_01_node_basic()
    suite.test_02_dll_init_is_empty()
    suite.test_03_add_basic_and_links()
    suite.test_04_append_basic_and_links()
    suite.test_05_append_to_empty()
    suite.test_06_iter_basic()
    suite.test_07_search()
    suite.test_08_remove_head_tail_middle_links()
    suite.test_09_remove_only_element_and_missing()
    suite.test_10_pop_tail_head_middle()
    suite.test_11_pop_errors_and_types()