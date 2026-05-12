# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.nref = None

# class LinkedList:
#     def __init__(self):
#         self.head = None

#     def __repr__(self):
#         if self.head is None:
#             return "[]"
#         else:
#             n = self.head
#             return_string =f"[{n.data}"
#             while n.nref:
#                 n = n.nref
#                 return_string += f", {n.data}"
#             return_string += "]"
#             return return_string
        
#     def __contains__(self,data):
#         n = self.head
#         while n is not None:
#             if n.data == data:
#                 return True
#             n = n.nref
#         return False
    
#     def __len__(self):
#         n = self.head
#         counter = 0
#         while n is not None:
#             counter += 1
#             n = n.nref
#         return counter
    
#     def append(self,data):
#         if self.head is None:
#             self.head = Node(data)
#         else:
#             n = self.head
#             while n.nref:
#                 n = n.nref
#             n.nref = Node(data)

#     def prepend(self,data):
#         new_node = Node(data)
#         new_node.nref = self.head
#         self.head = new_node

#     def insert(self,data,target):
#         if target == 0:
#             self.prepend(data)
#         else:
#             if self.head is None:
#                 print("LL is empty!")
#             else:
#                 n = self.head

#             for i in range (target-1):
#                 if n.nref is None:
#                     print("Index out of bounds")
#                 n = n.nref

#             new_node = Node(data)
#             new_node.nref = n.nref
#             n.nref = new_node

#     def delete(self,data):
#         n = self.head
#         if n is not None:
#             if n.data == data:
#                 self.head = n.nref
#             else:
#                 while n.nref:
#                     if n.nref.data == data:
#                         n.nref = n.nref.nref
#                         break
#                     n = n.nref

#     def pop(self,target):
#         if self.head is None:
#             print("LL is empty!")
#         else:
#             n = self.head
#             for i in range(target-1):
#                 if n.nref is None:
#                     raise ValueError("Linked list index out of range")
#                 n = n.nref

#             if n.nref is None:
#                 raise ValueError("Target index is out of range: node does not exist.")
#             else:
#                 n.nref = n.nref.nref

#     def get(self,target):
#         if self.head is None:
#             raise ValueError("Index out of bounds")
#         else:
#             n = self.head
#             for i in range(target):
#                 if n.nref is None:
#                     raise ValueError("Index out of bounds")
#                 n = n.nref
#             return n.data

# if __name__ == "__main__":

#     ll = LinkedList()
#     ll.append(10)
#     ll.append(20)
#     # ll.insert(12,1)
#     # ll.insert(26,0)
#     # ll.prepend(11)
#     # ll.delete(10)
#     # ll.pop(2)
#     # print(ll.get(2))
#     # print(10 in ll)
#     # print(48 in ll)
#     # val = ll.get(1)
#     # print(f" is {val}")

#     print(ll)




 # Doubly LL   
class Node:
    def __init__(self, value):
        self.value = value
        self.nref = None
        self.pref = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def __repr__(self):
        if self.head is None:
            return "[]"
        else:
            n = self.head
            return_string = f"[{n.value}" 

            while n.nref:
                n = n.nref
                return_string += f", {n.value}"
            return_string += "]"

            return return_string
        
    def __repr_reverse__(self):
        print(" ")
        if self.head is None:
            return"[]"
        else:
            n = self.head
            while n.nref is not None:
                n = n.nref
            while n is not None:
                return_string = f"[{n.value}"
                while n.pref:
                    n = n.pref
                    return_string += f", {n.value}"
                return_string += "]"
                return return_string
        
    def __contains__(self, value):
        n = self.head
        while n is not None:
            if n.value == value:
                return True
            n = n.nref
        return False
        
    def __len__(self):
        n = self.head
        counter = 0
        while n is not None:
            counter += 1
            n = n.nref
        return counter
        
    def append(self,value):
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            new_node = Node(value)
            new_node.pref = self.tail
            self.tail.nref = new_node
            self.tail = new_node

    def prepend(self,value):
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            new_node = Node(value)
            new_node.nref = self.head
            self.head.pref = new_node
            self.head = new_node

    def insert(self,value,index):
        if index == 0:
            self.prepend(value)
        else:
            if self.head is None:
                print("Index out of bounds")
            else:
                n = self.head
                for i in range(index-1):
                    if n.nref is None:
                        print("index out of bounds")
                    n = n.nref

                new_node = Node(value)
                new_node.nref = n.nref
                new_node.pref = n
                if n.nref is not None:
                    n.nref.pref = new_node
                n.nref = new_node

    def delete(self,value):
        n = self.head

        if n is not None:
            if n.value == value:
                self.head = n.nref
            else:
                while n.nref:
                    if n.nref.value == value:
                        if n.nref.nref is not None:
                            n.nref.nref.pref = n
                        n.nref = n.nref.nref
                        break
                    n = n.nref

    def pop(self,index):
        if self.head is None:
            print("DLL is empty")
        else:
            n = self.head

            for i in range(index-1):
                if n.nref is None:
                    print("Index exceeds list length,Target index is too high,DLL is index out of range")
                n = n.nref

            if n.nref is None:
                print("index out of bounds which is I took like 70",f"Index {index} is out of range!")
            else:
                if n.nref.nref is not None:
                    n.nref.nref.pref = n
                n.nref = n.nref.nref

    def get(self,index):
        if self.head is None:
            print("DLL is empty")
        else:
            n = self.head
            for i in range(index):
                if n.nref is None:
                    print("index out of bounds")
                n = n.nref
            return n.value
        
if __name__ == "__main__":
    ll = DoublyLinkedList()
    # ll.append(11)
    # ll.insert(5, 0)
    # ll.insert(10, 2)
    # ll.insert(12, 3)
    # ll.insert(9,4)
    # ll.insert(2,0)
    # ll.prepend(55)
    # ll.prepend(22)
    # ll.delete(10)
    # ll.delete(12)
    ll.pop(1)
    # print(ll.get(2))
    # print(56 in ll)
    # # print(ll)
    print(ll.__repr__())
    print(ll.__repr_reverse__())