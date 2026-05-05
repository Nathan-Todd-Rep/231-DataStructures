#Nathan Todd
#CSC 231, section 001


class Set:
    def __init__(self, capacity):
        self.capacity = capacity
        self.buckets = [[] for _ in range(capacity)]
        self.size = 0
   
    def __str__(self):
        items = [item for bucket in self.buckets for item in bucket]
        return f"Set({items})"

    def _hash(self,item):
        return hash(item) % self.capacity

    def get_index(self,value):
        index = self._hash(value)
        return index

    def add(self,value):
            slot = self.get_index(value)
            for item in self.buckets[slot]:
                if value == item:
                    return
            else:
                self.buckets[slot].append(value)
                self.size += 1

    def contains(self,value):
        slot = self.get_index(value)
        for item in self.buckets[slot]:
            if item == value:
                return True
        else:
            return False


    def remove(self,value):
        slot = self.get_index(value)
        for item in self.buckets[slot]:
            if value == item:
                self.buckets[slot].remove(value)
                self.size -=1



    def __len__(self):
        return self.size




if __name__ == "__main__":
    # Your driver goes here
    print("")
    s = Set(3)
    print("Loading set with a capacity of 3...")
    print(s,"\n")
    print("Getting index at 2...")
    print(s.get_index(2),"\n")
    print("Adding 4 items...")
    s.add('Sawyer')
    s.add('Andrew')
    s.add('Claudia')
    s.add('Nathan')
    print(s,"\n")
    print("Calling contains,remove,len...")
    print(s.contains('Nathan'))
    s.remove('Nathan')
    print(not s.contains('Nathan'))
    print(len(s),"\n")

    print(s)

    
    # You may comment out the calls to the test_xxx() functions to reduce the amount printed to the screen as you work.
    # Uncomment them when you are ready to test.
    
    from tests import SetTests
    import sys
    suite = SetTests(sys.modules[__name__])
    #suite.test_01_init_basic()
    #suite.test_02_get_index()
    #suite.test_03_add_and_contains_basic()
    #suite.test_04_add_duplicates_no_increase()
    #suite.test_05_remove_basic()
    #suite.test_06_remove_missing()
    #suite.test_07_len()
    #suite.test_08_str()
    #suite.test_09_hash_strings_or_other_types()

    