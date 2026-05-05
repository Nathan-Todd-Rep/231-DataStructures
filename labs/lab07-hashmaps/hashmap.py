#Nathan Todd

#CSC 231, section 001

class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None


class HashMap:
    def __init__(self, size=10):
        self.size = size
        self.table = [None] * self.size
        self.keys = []

    def _hash(self, key):
        return hash(key) % self.size

    def __setitem__(self, key, value):
        index = self._hash(key)
        node = self.table[index]

        #Move across.
        while node is not None:
            if node.key == key:
                node.value = value
                return
            node = node.next


        new_node = Node(key, value)
        new_node.next = self.table[index]
        self.table[index] = new_node


        self.keys.append(key)

    def __getitem__(self, key):
        index = self._hash(key)
        node = self.table[index]

        while node is not None:
            if node.key == key:
                return node.value
            node = node.next

        raise KeyError(key)

    def __delitem__(self, key):
        index = self._hash(key)
        node = self.table[index]
        prev = None

        while node is not None:
            if node.key == key:
                if prev is None:
                    self.table[index] = node.next
                else:
                    prev.next = node.next
                self.keys.remove(key)
                return
            prev = node
            node = node.next

        raise KeyError(key)

    def __contains__(self, key):
        index = self._hash(key)
        node = self.table[index]

        while node is not None:
            if node.key == key:
                return True
            node = node.next

        return False

    def get_keys(self):
        return list(self.keys)





if __name__ == '__main__':
    from tests import HashMapTests
    import sys
    suite = HashMapTests(sys.modules[__name__])
    suite.test_01_set_and_get()
    suite.test_02_overwrite_value()
    suite.test_03_contains()
    suite.test_04_getitem_key_error()
    suite.test_05_delete_existing_key()
    suite.test_06_delete_missing_key_error()
    suite.test_07_get_keys_content()
    suite.test_08_collision_handling()