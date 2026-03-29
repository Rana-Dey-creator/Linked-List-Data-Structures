# class Node:
#     def __init__(self, value):
#         self.value = value
#         self.next = None

# class LinkedList:
#     def __init__(self):
#         self.head = None
#     # 0(n) - linear time
#     def __repr__(self):
#         if self.head is None:
#             return "[]"
#         else:
#             last = self.head

#             return_string = f"[{last.value}"

#             while last.next:
#                 last = last.next
#                 return_string += f", {last.value}"
#             return_string += "]"

#             return return_string
    
#     # 0(n) - linear time
#     def __contains__(self, value):
#         last = self.head
#         while last is not None:
#             if last.value == value:
#                 return True
#             last = last.next
#         return False
    
#     # 0(n) linear time
#     def __len__(self):
#         last = self.head
#         counter = 0
#         while last is not None:
#             counter += 1
#             last = last.next
#         return counter
#     # 0(n)-Linear time
#     def append(self, value):
#         if self.head is None:
#             self.head = Node(value)
#         else:
#             last = self.head
#             while last.next:
#                 last = last.next
#             last.next = Node(value)
#     # 0(1)-constant time
#     def prepend(self, value):
#         first_node = Node(value)
#         first_node.next = self.head
#         self.head = first_node
#     # 0(n) -linear time
#     def insert(self, value, index):
#         if index == 0:
#             self.prepend(value)
#         else:
#             if self.head is None:
#                 raise ValueError("Index out of bounds")
#             else:
#                 last = self.head

#                 for i in range(index-1):
#                     if last.next is None:
#                         raise ValueError("Index out of bounds")
#                     last = last.next

#                 new_node = Node(value)
#                 new_node.next = last.next
#                 last.next = new_node


#     #0(n) - linear time
#     def delete(self, value):
#         last = self.head

#         if last is not None:
#             if last.value == value:
#                 self.head = last.next
#             else:
#                 while last.next:
#                     if last.next.value == value:
#                         last.next = last.next.next
#                         break
#                     last = last.next
#     # 0(n) - linear time
#     def pop(self, index):
#         if self.head is None:
#             raise ValueError("Index out of bounds")
#         else:
#             last = self.head
#             for i in range(index-1):
#                 if last.next is None:
#                     raise ValueError(" for Index out of ")
#                 last = last.next

#             if last.next is None:
#                 raise ValueError("Index  bounds")
#             else:
#                 last.next = last.next.next


#     # 0(n) linear time
#     def get(self, index):
#         if self.head is None:
#             raise ValueError("Index out of bounds")
#         else:
#             last = self.head
#             for i in range(index):
#                 if last.next is None:
#                     raise ValueError("index out of bounds")
#                 last = last.next
#             return last.value

# if __name__ == "__main__":
#     ll = LinkedList()

#     ll.append(10)
#     ll.append(5)
#     ll.append(8)
#     ll.append(22)
#     ll.append(9)
#     # ll.append(7)
#     # ll.prepend(100)
#     # ll.insert(200, 5)
#     ll.pop(0)
#     ll.pop(1)
#     ll.pop(2)
#     ll.pop(0)
#     ll.pop(1)
#     # print(ll.get(2))
#     # print(8 in ll)
#     # print(48 in ll)
#     # ll.delete(8)
   
#     print(ll)



# # Doubly LL   
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        self.previous = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    def __repr__(self):
        if self.head is None:
            return "[]"
        else:
            last = self.head
            return_string = f"[{last.value}" 

            while last.next:
                last = last.next
                return_string += f", {last.value}"
            return_string += "]"

            return return_string
        
    def __contains__(self, value):
        last = self.head
        while last is not None:
            if last.value == value:
                return True
            last = last.next
        return False
        
    def __len__(self):
        last = self.head
        counter = 0
        while last is not None:
            counter += 1
            last = last.next
        return counter
        
    def append(self,value):
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            last_node = Node(value)
            last_node.previous = self.tail
            self.tail.next = last_node
            self.tail = last_node

    def prepend(self,value):
        if self.head is None:
            self.head = Node(value)
            self.tail = self.head
        else:
            first_node = Node(value)
            first_node.next = self.head
            self.head.previous = first_node
            self.head = first_node

    def insert(self,value,index):
        if index == 0:
            self.prepend(value)
        else:
            if self.head is None:
                raise ValueError("Index out of bounds")
            else:
                last = self.head
                for i in range(index-1):
                    if last.next is None:
                        raise ValueError("Index out of bounds")
                    last = last.next

                new_node = Node(value)
                new_node.next = last.next
                new_node.previous = last
                if last.next is not None:
                    last.next.previous = new_node
                last.next = new_node

    def delete(self,value):
        last = self.head
        
        if last is not None:
            if last.value == value:
                self.head = last.next
            else:
                while last.next:
                    if last.next.value == value:
                        if last.next.next is not None:
                            last.next.next.previous = last
                        last.next = last.next.next
                        break
                    last = last.next

    def pop(self,index):
        if self.head is None:
            raise ValueError("Index out of bounds")
        else:
            last = self.head

            for i in range(index-1):
                if last.next is None:
                    raise ValueError("Index out of bounds")
                last = last.next

            if last.next is None:
                raise ValueError("Index out of bounds")
            else:
                if last.next.next is not None:
                    last.next.next.previous = last
                last.next = last.next.next

    def get(self,index):
        if self.head is None:
            raise ValueError("Index out of bounds")
        else:
            last = self.head
            for i in range(index):
                if last.next is None:
                    raise ValueError("Index out of bounds")
                last = last.next
            return last.value
        
if __name__ == "__main__":
    ll = DoublyLinkedList()
    ll.append(11)
    ll.insert(5, 0)
    ll.insert(10, 2)
    ll.insert(12, 0)
    ll.insert(9,0)
    ll.insert(2,0)
    ll.prepend(55)
    ll.delete(10)
    # ll.pop()
    print(ll.get(0))
    print(56 in ll)
    print(ll)


