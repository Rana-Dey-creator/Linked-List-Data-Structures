class BST:
    def __init__(self,key):
        self.key = key
        self.lchild = None
        self.rchild = None

    def insert(self,data):
        if self.key is None:
            self.key = data
            return
        if self.key == data:
            return
        if self.key > data:
            if self.lchild:
                self.lchild.insert(data)
            else:
                self.lchild = BST(data)
        else:
            if self.rchild:
                self.rchild.insert(data)
            else:
                self.rchild = BST(data)

    def search(self,data):
        if self.key == data:
            print("Node is found!")
            return
        if data < self.key:
            if self.lchild:
                self.lchild.search(data)
            else:
                print("Node is not present in tree!")
        else:
            if self.rchild:
                self.rchild.search(data)
            else:
                print("Node is not present in tree!")

    def preorder(self):  # root left right
        print("Pre-order", end = " ")
        print(self.key, end = " ")
        if self.lchild:
            self.lchild.preorder()
        if self.rchild:
            self.rchild.preorder()

    def inorder(self):   # left  root  right 
        print("In-order", end = " ")
        if self.lchild:
            self.lchild.inorder()
        print(self.key, end = " ")
        if self.rchild:
            self.rchild.inorder()

    def postorder(self):   #  left  right  root
        print("Post-order", end = " ")
        if self.lchild:
            self.lchild.postorder()
        if self.rchild:
            self.rchild.postorder()
        print(self.key, end=" ")

    def delete(self,data):
        if self.key is None:
            print("Tree is empty!")
            return
        if data < self.key:
            if self.lchild:
                self.lchild = self.lchild.delete(data)
            else:
                print("Given None is not present in the tree")
        elif data > self.key:
            if self.rchild:
                self.rchild = self.rchild.delete(data)
            else:
                print("Given node is not present in the tree")
        else:
            if self.lchild is None:
                temp = self.rchild
                self = None
                return temp
            if self.rchild is None:
                temp = self.lchild
                self = None
                return temp
            node = self.rchild
            while node.lchild:
                node = node.lchild
            self.key = node.key
            self.rchild = self.rchild.delete(node.key)
        return self
    
    def delete(self,data,curr):
        if self.key is None:
            print("Tree is empty!")
            return
        if data < self.key:
            if self.lchild:
                self.lchild = self.lchild.delete(data,curr)
            else:
                print("Given Node is not present in the tree")
        elif data > self.key:
            if self.rchild:
                self.rchild = self.rchild.delete(data,curr)
            else:
                print("Given node is not present in the tree")
        else:
            if self.lchild is None:
                temp = self.rchild
                if data == curr:
                    self.key = temp.key
                    self.lchild = temp.lchild
                    self.rchild = temp.rchild
                    temp = None
                    return
                self = None
                return temp
            if self.rchild is None:
                temp = self.lchild
                if data == curr:
                    self.key = temp.key
                    self.lchild = temp.lchild
                    self.rchild = temp.rchild
                    temp = None
                    return
                self = None
                return temp
            node = self.rchild
            while node.lchild:
                node = node.lchild
            self.key = node.key
            self.rchild = self.rchild.delete(node.key,curr)
        return self

    def count(self,node):
        if node is None:
            return 0
        return 1 + self.count(node.lchild) + self.count(node.rchild)

    def min_node(self):
        current = self
        while current.lchild:
            current = current.lchild
        print("node with smallest key is :",current.key)

    def max_node(self):
        current = self
        while current.rchild:
            current = current.rchild
        print("node with maxmum key is :",current.key)


root = BST(10)
# print(root.key)
# print(root.lchild)
# print(root.rchild)
list1 = [20,4,30,4,1,5,6]
for i in list1:
    root.insert(i)
print(root.count(root))
print("preorder")
root.preorder()
if root.count(root)>1:
    root.delete(4,1)
    root.delete(30,root.key)
else:
    print("can't perform deletion operation!")

print()
root.preorder()

# root.search(1)
# print("Pre-order")
# root.preorder()
# print()
# print("In-order")
# root.inorder()
# print()
# print("post-order")
# root.postorder()
# print()
root.delete(5,5)
print("after deleteing:")
root.preorder()
