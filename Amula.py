class Node:
    def __init__(self,data):
        self.data = data
        self.ref = None

class LinkedList:
     def __init__(self):
          self.head = None

     def __print_ll__(self):
        if self.head is None:
            print("Linked List is empty!")
        else:
            n = self.head
            while n is not None:
                print(n.data, "--->",end = "")
                n = n.ref
                

     def add_begin(self,data):
          new_node = Node(data)
          new_node.ref = self.head
          self.head = new_node 

     def add_end(self,data):
             new_node = Node(data)

             if self.head is None:
                  self.head = new_node
             else:
                  n = self.head
                  while n.ref is not None:
                       n = n.ref
                  n.ref = new_node

     def add_after(self,data,x):
             n = self.head
             while n is not None:
                  if x==n.data:
                       break
                  n = n.ref
             if n is None:
                print("node is not present")
             else:
                new_node = Node(data)
                new_node.ref = n.ref
                n.ref = new_node

     def add_before(self,data,x):
             if self.head is None:
                  print("Linked List is empty")
                  return
             if self.head.data == x:
                  new_node = Node(data)
                  new_node.ref = self.head
                  self.head = new_node 
                  return
             n = self.head
             while n.ref is not None:
                  if n.ref.data==x:
                       break
                  n = n.ref 
             if n.ref is None:
                  print("None is not found!")
             else:
                  new_node = Node(data)
                  new_node.ref = n.ref
                  n.ref = new_node

     def insert_empty(self,data):
             if self.head is None:
                  new_node = Node(data)
                  self.head = new_node
             else:
                print("Linked list is not empty!")
      

     def delete_begin(self):
             if self.head is None:
                  print("LL is empty so we can't delete nodes!")
             else:
                  self.head = self.head.ref

     def delete_end(self):
             if self.head is None:
                  print("LL is empty so we can't delete nodes!")
             elif self.head.ref is None:
                  self.head = None 
             else:
                 n = self.head
                 while n.ref.ref is not None:
                      n = n.ref
                 n.ref = None

     def delete_by_value(self,x):
          
             if self.head is None:
                  print("can't delete ll is empty!")
                  return
             if x == self.head.data:
                  self.head = self.head.ref
                  return
             n = self.head
             while n.ref is not None:
                  if x==n.ref.data:
                       break
                  n=n.ref
                  if n.ref is None:
                       print("Node is not present!")
                  else:
                       n.ref=n.ref.ref


ll = LinkedList()
ll.add_begin(10)
ll.add_begin(20)
ll.add_begin(40)
ll.insert_empty(10)
ll.add_after(55,10)
ll.add_before(57,20)
ll.delete_begin()
ll.add_end(30)
ll.__print_ll__()

# ll = LinkedList()
# ll.insert_empty(20)
# ll.__print_ll__()