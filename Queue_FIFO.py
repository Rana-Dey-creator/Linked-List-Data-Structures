class Node:
    def __init__(self, value):
        self.value = value
        self.nref = None

class Queue:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
    # 0(1) - constant time
    def __len__(self):
        return self.size
    
    # 0(n) - linear time
    def __repr__(self):
        items = []
        current_item = self.head

        while current_item is not None:
            items.append(str(current_item.value))
            current_item = current_item.nref

        return ','.join(items)
    # 0(1) - constant time
    def enqueue(self, value):
        new_node = Node(value)
        
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail.nref = new_node
            self.tail = new_node

        self.size += 1

    # 0(1) - constant time
    def dequeue(self):
        if self.head is None:
            print("Queue is empty")

        dequeue_value = self.head.value
        self.head = self.head.nref

        if self.head is None:
            self.tail = None

        self.size -= 1
        
        return dequeue_value
    
    # 0(1) - constant time
    def peek(self):
        if self.head is None:
            raise IndexError("Queue is empty")
        return self.head.value

    # 0(1) - constant time
    def is_empty(self):
        return self.head is None


if __name__ == '__main__':
    queue = Queue()

    queue.enqueue(10)
    queue.enqueue(20)
    queue.enqueue(30)

    print(queue)
    print(len(queue))
    print(queue.is_empty())
    print(queue.dequeue())
    print(queue.peek())
    # print(queue.dequeue())
    print(queue)
    print(len(queue))
