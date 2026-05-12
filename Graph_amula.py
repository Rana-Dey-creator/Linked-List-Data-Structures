# def add_node(v):
#     global node_count
#     if v in nodes:
#         print(v,"is already present in the graph")
#     else:
#         node_count = node_count + 1
#         nodes.append(v)
#         for n in graph:
#             n.append(0)
#         temp = []
#         for i in range(node_count):
#             temp.append(0)
#         graph.append(temp)

# def add_edge(v1,v2, cost):
#     if v1 not in nodes:
#         print(v1, "is not present in the graph")
#     elif v2 not in nodes:
#         print(v2, "is not present in the graph")
#     else:
#         index1 = nodes.index(v1)
#         index2 = nodes.index(v2)
#         graph[index1][index2] = cost
#         graph[index2][index1] = cost 


# def add_2_edge(v1,v2):
#     if v1 not in nodes:
#         print(v1, "is not present in the graph")
#     elif v2 not in nodes:
#         print(v2, "is not present in the graph")
#     else:
#         index1 = nodes.index(v1)
#         index2 = nodes.index(v2)
#         graph[index1][index2] = 1
#         graph[index2][index1] = 1

# def print_graph():
#     for i in range(node_count):
#         for j in range(node_count):
#             print(format(graph[i][j],"<3"), end = " ")
#         print()


# nodes = []
# graph = []
# node_count = 0
# print("Before adding nodes")
# print(nodes)
# print(graph)
# add_node("A")
# add_node("B")
# add_node("D")
# add_edge("A","B",10)
# add_edge("A","D",5)

# add_2_edge("A","B")
# add_2_edge("A","D")
# print("After adding nodes")
# print("nodes:", nodes)
# print(graph)
# print_graph()





def add_node(v):
    if v in graph:
        print(v, "is already present in graph")
    else:
        graph[v] = []

def add_edge(v1,v2):
    if v1 not in graph:
        print(v1, "is not present in the praph")
    elif v2 not in graph:
        print(v2, "is not present in the graph")
    else:
        graph[v1].append(v2)
        graph[v2].append(v1)

# def add_edge(v1,v2,cost):
#     if v1 not in graph:
#         print(v1, "is not present in the praph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         list1 = [v2,cost]
#         list2 = [v1,cost]
#         graph[v1].append(list1)
#         graph[v2].append(list2)

def delete_node(v):
    if v not in graph:
        print(v,"is not present in the graph")
    else:
        graph.pop(v)
        for i in graph:
            list1 = graph[i]
            if v in list1:
                list1.remove(v)


def delete_node(v):
    if v not in graph:
        print(v,"is not present in the graph")
    else:
        graph.pop(v)
        for i in graph:
            list1 = graph[i]
            for j in list1:
                if v == j[0]:
                    list1.remove(j)
                    break


# def delete_edge(v1,v2):
#     if v1 not in graph:
#         print(v1,"is not present in the graph")
#     elif v2 not in graph:
#         print(v2,"is not present in the graph")
#     else:
#         # graph[v1].remove(v2)
#         # graph[v2].remove(v1)
#         if v2 in graph[v1]:
#             graph[v1].remove(v2)
#             graph[v2].remove(v1)

def delete_edge(v1,v2,cost):
    if v1 not in graph:
        print(v1,"is not present in the graph")
    elif v2 not in graph:
        print(v2,"is not present in the graph")
    else:
        if v2 in graph[v1]:
            graph[v1].remove(v2)
            #graph[v2].remove(v1)


def delete_edge(v1,v2,cost):
    if v1 not in graph:
        print(v1,"is not present in the graph")
    elif v2 not in graph:
        print(v2,"is not present in the graph")
    else:
        temp = [v1,cost]
        temp1 = [v2,cost]
        if temp1 in graph[v1]:
            graph[v1].remove(temp1)
            graph[v2].remove(temp)

graph = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_edge("A","B")
# add_edge("A","C")
delete_node("A")
# add_node("A")
# add_node("B")
# add_node("C")
# add_edge("A","B",10)
# add_edge("A","C",5)

add_node("A")
add_node("B")
add_node("C")
add_node("D")
add_node("E")
add_node("F")
add_node("G")
add_edge("A","B")
add_edge("B","E")
add_edge("A","C")
add_edge("B","D")
add_edge("F","C")
add_edge("F","G")
add_edge("G","D")
print(graph)
# delete_node("C")
delete_edge("c","D")
print(graph)





# nodes = []
# node_count = 0
# graph = []


# def add_node(v):
#     global nodes,node_count,graph
#     if v in nodes:
#         print(v,"is already present in", nodes)
#     else:
#         node_count = node_count + 1
#         nodes.append(v)
#         for n in graph:
#             n.append(0)
#         temp = []
#         for i in range(node_count):
#             temp.append(0)
#         graph.append(temp)


# def add_edge(v1,v2,e):
#     global graph
#     if v1 not in nodes:
#         print("No")
#     elif v2 not in nodes:
#         print("No")
#     else:
#         index1 = nodes.index(v1)
#         index2 = nodes.index(v2)
#         graph[index1][index2] = e
#         graph[index2][index1] = e

# def delete_node(v):
#     global node_count
#     if v not in nodes:
#         print(v, "is not present in the graph")
#     else:
#         index1 = nodes.index(v)
#         node_count = node_count-1
#         nodes.remove(v)
#         graph.pop(index1)
#         for i in graph:
#             i.pop(index1)

# def delete_edge(v1,v2):
#     if v1 not in nodes:
#         print(v1,"is not present in graph")
#     elif v2 not in nodes:
#         print(v2,"is not present in graph")
#     else:
#         index1 = nodes.index(v1)
#         index2 = nodes.index(v2)
#         graph[index1][index2] = 0
#         # graph[index2][index1] = 0


# def print_graph():
#     for i in range(node_count):
#         for j in range(node_count):
#             print(format(graph[i][j],'<3'),end=" ")
#         print() 


# add_node("A")
# add_node("B")
# add_node("C")
# add_edge("A","B",10)
# add_edge("A","C",5)
# print_graph()
# delete_edge("A","C")
# # delete_node("C")
# print("graph after deleting:")
# #print(graph)
# print_graph()
# print("nodes:",nodes)
# print("node_count",node_count)

