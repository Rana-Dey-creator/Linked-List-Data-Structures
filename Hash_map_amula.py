table_size = 10
hash_table = [[] for _ in range(table_size)]

def hashing(key):
    return hash(key)%table_size

def insert(key,value):
    index = hashing(key)
    for item in hash_table[index]:
        if item[0] == key:
            item[1] = value
            return
    hash_table[index].append([key,value])

def search(key):
    index = hashing(key)
    for item in hash_table[index]:
        if item[0] == key:
            return item[1]
    return None

def delete(key):
    index = hashing(key)
    for i,item in enumerate(hash_table[index]):
        if item[0] == key:
            del hash_table[index][i]
            return True
    return False

def display():
    for i,item in enumerate(hash_table):
        print("bucket",i,":",item)

display()
insert("1","apple")
insert("2","bat")
insert("3","cat")
print("after insertion:")
display()
print("value of key a :",search("1"))
if delete("2"):
    print("deleted")
else:
    print("key is not found")
print("after deletion")
display()







table_size = 10
hash_table = [None]*table_size
DELETED = object()

def hashing (key):
    return hash(key)%table_size

def insert(key,value):
    index = hashing(key)
    original_index = index
    while hash_table[index] is not None and hash_table[index] is not DELETED:
        if hash_table[index][0] == key:
            hash_table[index][1] = value
            return
        index = (index+1)%table_size
        if index == original_index:
            raise Exception("HashTable is full")
    hash_table[index] = (key,value)

def display():
    for i,item in enumerate(hash_table):
        if item is DELETED:
            print("index",i,":",DELETED)
        else:
            print("index",i,":",item)

print("****beginning****")
display()
print("-------------------")

insert("1","apple")
insert("2","bat")
insert("c", "cat")
print("after insertion:")
display()
if delete("4"):
    print("deleted")
else:
    print("key is not found")
print("after deletion")
print("--------------------")



table_size = 10
hash_table = [None]*table_size
DELETED = object()

def hashing(key):
    return hash(key)%table_size

def insert(key,value):
    index = hashing(key)
    original_index = index
    while hash_table[index] is not None and hash_table[index] is not DELETED:
        if hash_table[index][0] == key:
            hash_table[index][1] = value
            return
        index = (index + 1)%table_size
        if index == original_index:
            print("HashTable is Full")
            return
    hash_table[index] = (key,value)

def search(key):
    index = hashing(key)
    original_index = index
    while hash_table[index] is not None:
        if hash_table[index] is not DELETED and hash_table[index][0] == key:
            return hash_table[index][1]
        index = (index + 1)%table_size
        if index == original_index:
            break
    return None

def delete(key):
    index = hashing(key)
    original_index = index
    while hash_table[index] is not None:
        if hash_table[index] is not DELETED and hash_table[index][0] == key:
            hash_table[index] = DELETED
            return True
        index = (index + 1)%table_size
        if index == original_index:
            break
    return False
    
def display():
    for i,item in enumerate (hash_table):
        if item is DELETED:
            print("index",i,": DELETED")
        else:
            print ("index",i,":",item)


print("****beginning****")
display()
print("-------------------")
insert("1","apple")
insert("2","bat")
insert("3", "cat")
print("after insertion:")
if delete("4"):
    print("deleted")
else:
    print("key is not found")
print("after deletion")
display()
print("--------------------")
print("Search Operation:")
print("value of key a:",search("1"))
print("-------------------")

