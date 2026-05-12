Queue = []
def enqueue():
    element = input("Enter the element:")
    Queue.append(element)
    print(element,"is added to queue!")

def dequeue():
    if not Queue:
        print("queue is empty!")
    else:
        e = Queue.pop(0)
        print("removed element:", e)

def display():
    print(Queue)


while True:
    print("Select the operation 1. add 2. remove 3. show 4. quit")
    choice = int(input())
    if choice == 1:
        enqueue()
    elif choice == 2:
        dequeue()
    elif choice == 3:
        display()
    elif choice == 4:
        break
    else:
        print("Enter the correct operation!")




