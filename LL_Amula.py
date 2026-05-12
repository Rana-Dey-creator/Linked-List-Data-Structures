class Node:
    def __init__(self,data):
        self.data = data
        self.nref = None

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
                n = n.nref
                

     def add_begin(self,data):
          new_node = Node(data)
          new_node.nref = self.head
          self.head = new_node 

     def add_end(self,data):
             new_node = Node(data)

             if self.head is None:
                  self.head = new_node
             else:
                  n = self.head
                  while n.nref is not None:
                       n = n.nref
                  n.nref = new_node

     def add_after(self,data,target):
             n = self.head
             while n is not None:
                  if target==n.data:
                       break
                  n = n.nref
             if n is None:
                print("node is not present")
             else:
                new_node = Node(data)
                new_node.nref = n.nref
                n.nref = new_node

     def add_before(self,data,target):
             if self.head is None:
                  print("Linked List is empty")
                  return
             if self.head.data == target:
                  new_node = Node(data)
                  new_node.nref = self.head
                  self.head = new_node 
                  return
             n = self.head
             while n.nref is not None:
                  if n.nref.data==target:
                       break
                  n = n.nref 
             if n.nref is None:
                  print("Node is not found!")
             else:
                  new_node = Node(data)
                  new_node.nref = n.nref
                  n.nref = new_node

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
                  self.head = self.head.nref

     def delete_end(self):
             if self.head is None:
                  print("LL is empty so we can't delete nodes!")
             elif self.head.nref is None:
                  self.head = None 
             else:
                 n = self.head
                 while n.nref.nref is not None:
                      n = n.nref
                 n.nref = None

     def delete_by_value(self,target):
          
             if self.head is None:
                  print("can't delete ll is empty!")
                  return
             if target == self.head.data:
                  self.head = self.head.nref
                  return
             n = self.head
             while n.nref is not None:
                  if target==n.nref.data:
                       break
                  n=n.nref
                  if n.nref is None:
                       print("Node is not present!")
                  else:
                       n.nref=n.nref.nref


ll = LinkedList()
ll.add_begin(10)
ll.add_begin(20)
ll.add_begin(40)
# ll.insert_empty(10)
# ll.add_after(55,10)
# ll.add_before(57,20)
# ll.delete_begin()
ll.add_end(30)
ll.__print_ll__()

# ll = LinkedList()
# ll.insert_empty(20)
# ll.__print_ll__()



# # DoublyLinkedList
# class Node:
#      def __init__(self,data):
#           self.data = data
#           self.nref = None
#           self.pref = None

# class DoublyLinkedList:
#      def __init__(self):
#           self.head = None
#           self.tail = None

#      def print_ll(self):
#           if self.head is None:
#                print("ll is empty")
#           else:
#                n = self.head
#                while n is not None:
#                     print(n.data, "--->",end=" ")
#                     n = n.nref

#      def print_ll_reverse(self):
#           print(" ")
#           if self.head is None:
#                print("ll is empty")
#           else:
#                n = self.head
#                while n.nref is not None:
#                     n = n.nref
#                while n is not None:
#                     print(n.data,"--->",end=" ")
#                     n = n.pref

#      def insert_empty(self,data):
#           if self.head is None:
#                new_node = Node(data)
#                self.head = new_node
#           else:
#                print("ll is not empty")

#      def add_begin(self,data):
#           new_node = Node(data)
#           if self.head is None:
#                self.head = new_node
#           else:
#                new_node.nref = self.head
#                self.head.pref = new_node
#                self.head = new_node 

#      def add_end(self,data):
#           new_node = Node(data)
#           if self.head is None:
#                self.head = new_node
#           else:
#                n = self.head
#                while n.nref is not None:
#                     n = n.nref
#                n.nref = new_node
#                new_node.pref = n

     
#      def add_after(self,data,target):
#           if self.head is None:
#                print("ll is empty!")
#           else:
#                n = self.head
#                while n is not None:
#                     if target == n.data:
#                          break
#                     n = n.nref
#                if n is None:
#                     print("Given Node is not present in Dll")
#                else:
#                     new_node = Node(data)
#                     new_node.nref = n.nref
#                     new_node.pref = n
#                     if n.nref is not None:
#                          n.nref.pref = new_node
#                     n.nref = new_node

#      def add_before(self,data,target):
#           if self.head is None:
#                print("ll is empty")
#           else:
#                n = self.head
#                while n is not None:
#                     if target == n.data:
#                          break
#                     n = n.nref
#                if n is None:
#                     print("Given Node is not present in Dll")
#                else:
#                     new_node = Node(data)
#                     new_node.nref = n
#                     new_node.pref = n.pref
#                     if n.pref is not None:
#                          n.pref.nref = new_node
#                     else:
#                          self.head = new_node
#                     n.pref = new_node

#      def delete_begin(self):
#           if self.head is None:
#                print("DLL is empty can't delete!")
#                return
#           if self.head.nref is None:
#                self.head = None
#                print("Dll is empty after deleting the node!")
#           else:
#                self.head = self.head.nref
#                self.head.pref = None

#      def delete_end(self):
#           if self.head is None:
#                print("Dll is empty can't delete!")
#                return
#           if self.head.nref is None:
#                self.head = None
#                print("Dll is empty after deleting the node!")
#           else:
#                n = self.head
#                while n.nref is not None:
#                     n = n.nref
#                n.pref.nref = None

#      def delete_by_value(self,target):
#           if self.head is None:
#                print("DLL is empty can't deleted!")
#                return
#           if self.head.nref is None:
#                if target == self.head.data:
#                     self.head = None
#                else:
#                     print("target is not present in DLL")
#                return
#           if self.head.data == target:
#                self.head = self.head.nref
#                self.head.pref = None
#                return
#           n = self.head
#           while n.nref is not None:
#                if target == n.data:
#                     break
#                n = n.nref
#           if n.nref is not None:
#                n.nref.pref = n.pref
#                n.pref.nref = n.nref
#           else:
#                if n.data == target:
#                     n.pref.nref = None
#                else:
#                     print("target is not present in dll!")    


# ll = DoublyLinkedList()
# # ll.insert_empty(10)
# # # ll.insert_empty(20)
# ll.add_begin(10)
# ll.add_begin(20)
# ll.add_begin(30)
# ll.add_begin(40)
# # ll.add_after(60,30)
# # ll.add_before(20,30)
# # ll.delete_begin()
# # ll.delete_end()
# # ll.delete_by_value(100)
# # ll.add_end(100)
# ll.print_ll()
# ll.print_ll_reverse()


