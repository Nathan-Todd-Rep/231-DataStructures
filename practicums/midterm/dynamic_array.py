#Nathan Todd
#CSC 231 section 001


class DynamicArray:

    def __init__(self, capacity):
        self.capacity = capacity
        self.array = [None] * capacity
        self.size = 0

    def resize(self):
        self.capacity *= 2


    def append(self,value):
        self.array[self.size] = value
        self.size += 1

    def get(self,i):
        return self.array[i]

    def set(self,i,value):
        self.array[i] = value

    def pop(self):
        poppedval = self.array.pop(self.size - 1)
        self.size -= 1
        return poppedval

    def get_size(self):
        return self.size
    
    def get_capacity(self):
        return self.capacity

    def __str__(self):
        return str(self.array[:self.size])





if __name__ == "__main__":
    # Your driver goes here
    

    # You may comment out the calls to the test_xxx() functions to reduce the amount printed to the screen as you work.
    # Uncomment them when you are ready to test.

    from tests import DynamicArrayTests
    import sys
    suite = DynamicArrayTests(sys.modules[__name__])
    #suite.test_01_init_and_basic_size_capacity()
    #suite.test_02_append_and_get()
    #suite.test_03_append_triggers_resize()
    #suite.test_04_get_set_valid_indices()
    #suite.test_05_pop_basic()
    #suite.test_06_str_representation()