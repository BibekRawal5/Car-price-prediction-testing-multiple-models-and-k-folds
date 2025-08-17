import random

class MyClass:
    def __init__(self):
        self.values = []
        self.length = -1
        self.hash_table = dict()

    def insert_value(self, x):
        if (self.hash_table.get(x) == None):
            self.values.append(x)
            self.length += 1
            self.hash_table[x] = self.length
            

    def remove(self, x):
        if not(self.hash_table.get(x) == None):
            ind = self.hash_table[x]
            tmp = self.values[ind]
            self.values[ind] = self.values[self.length]
            self.values[self.length] = tmp
            
            self.values.pop()
            self.length -= 1
            del self.hash_table[x]
            
    def get_random(self):
        return random.choice(self.values)

obj = MyClass()
obj.insert_value(9)
obj.insert_value(9)

obj.insert_value(9)
obj.insert_value(9)
obj.insert_value(9)
obj.insert_value(9)
obj.insert_value(9)

obj.insert_value(3)
obj.insert_value(4)
obj.remove(3)
obj.remove(3)
print(obj.get_random())
print(obj.values)
    
