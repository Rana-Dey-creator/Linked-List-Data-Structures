class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def __repr__(self):
        if self.head is None:
            return "[]"
        else:
            n = self.head
            return_string =f"[{n.data}"
            while n.next:
                n = n.next
                return_string += f", {n.data}"
            return_string += "]"
            return return_string
        
    def __contains__(self,data):
        n = self.head
        while n is not None:
            if n.data == data:
                return True
            n = n.next
        return False
    
    def __len__(self):
        n = self.head
        counter = 0
        while n is not None:
            counter += 1
            n = n.next
        return counter
    
    def append(self,data):
        if self.head is None:
            self.head = Node(data)
        else:
            n = self.head
            while n.next:
                n = n.next
            n.next = Node(data)

    def prepend(self,data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert(self,data,x):
        if x == 0:
            self.prepend(data)
        else:
            if self.head is None:
                raise ValueError("Index out of bounds")
            else:
                n = self.head

            for i in range (x-1):
                if n.next is None:
                    raise ValueError("Index out of bou")
                n = n.next

            new_node = Node(data)
            new_node.next = n.next
            n.next = new_node

    def delete(self,data):
        n = self.head
        if n is not None:
            if n.data == data:
                self.head = n.next
            else:
                while n.next:
                    if n.next.data == data:
                        n.next = n.next.next
                        break
                    n = n.next

    def pop(self,x):
        if self.head is None:
            raise ValueError("Index out of bounds")
        else:
            n = self.head
            for i in range(x-1):
                if n.next is None:
                    raise ValueError("Index out of bounds")
                n = n.next

            if n.next is None:
                raise ValueError("Index out of biunds")
            else:
                n.next = n.next.next

    def get(self,x):
        if self.head is None:
            raise ValueError("Index out of bounds")
        else:
            n = self.head
            for i in range(x):
                if n.next is None:
                    raise ValueError("Index out of bounds")
                n = n.next
            return n.data

if __name__ == "__main__":

    ll = LinkedList()
    ll.append(10)
    ll.append(20)
    # ll.prepend(11)
    ll.insert(27,2)
    # ll.pop(3)
    print(ll.get(2))
    print(10 in ll)
    print(48 in ll)
    val = ll.get(1)
    print(f" is {val}")

    print(ll)



