class Node:
    def __init__(self, value):
        self.value = value
        self.nref = Node

class Stack:
    def __init__(self):
        self.top = None
        self.size = 0

    # 0(1) - constant time
    def __len__(self):
        return self.size
    
    # 0(n) - linear time
    def __repr__(self):
        items = []
        current_item = self.top

        while current_item is not None:
            items.append(str(current_item.value))
            current_item = current_item.nref

        return ','.join(items)

    # 0(1) - constant time
    def push(self, value):
        new_node = Node(value)
        new_node.nref = self.top
        self.top = new_node

        self.size += 1

    # 0(1) - constant time
    def pop(self):
        if self.top is None:
            raise ValueError("Stack is empty")
        
        pop_value = self.top.value
        self.top = self.top.nref

        self.size -= 1

        return pop_value

    # 0(1) - constant time
    def peek(self):
        if self.top is None:
            raise ValueError("Stack is empty")
        return self.top.value
    
    # 0(1) - constant time
    def is_empty(self):
        return self.top is None
    
if __name__ == '__main__':
    stack = Stack()

    stack.push(10)
    stack.push(20)
    stack.push(30)

    print(stack)
    print(stack.peek())
    # print(stack.pop())
    print(stack.pop())
    print(stack)
    print(stack.is_empty())
    