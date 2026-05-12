# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []
#         graph1[v] = []

# def add_edge(v1,v2):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append(v2)
#         graph[v2].append(v1)
#         graph1[v2].append(v1)
#         graph1[v1].append(v2)


# def DFS(node,visited,graph):
#     if node not in graph:
#         print("Node is not present in the graph")
#         return
#     if node not in visited:
#         print(node)
#         visited.add(node)
#         for i in graph[node]:
#             DFS(i,visited,graph)


# def BFS(node,graph,visited1):
#     if node not in graph:
#         print("Node is not present in the graph")
#         return
#     Queue = []
#     Queue.append(node)
#     visited1.add(node)
#     while Queue:
#         current = Queue.pop(0)
#         print(current)
#         for i in graph[current]:
#             if i not in visited1:
#                 Queue.append(i)
#                 visited1.add(i)


# visited = set()
# visited1 = set()
# graph = {}
# graph1 = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")
# add_edge("A","B")
# add_edge("B","C")
# add_edge("A","C")
# add_edge("B","D")
# add_edge("F","C")
# add_edge("F","G")
# add_edge("G","D")
# print(graph)
# DFS("A",visited,graph)
# # DFSiterative("D",graph)
# print("BFS")
# BFS("A",graph,visited1)





# from collections import deque
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []
#         graph1[v] = []

# def add_edge(v1,v2):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append(v2)
#         graph[v2].append(v1)
#         graph1[v2].append(v1)
#         graph1[v1].append(v2)


# def DFS(node,visited,graph):
#     if node not in graph:
#         print("Node is not present in the graph")
#         return
#     if node not in visited:
#         print(node)
#         visited.add(node)
#         for i in graph[node]:
#             DFS(i,visited,graph)


# def BFS(node,graph,visited1):
#     if node not in graph:
#         print(node,"is not present in the graph")
#         return
#     Queue = deque()
#     Queue.append(node)
#     visited1.add(node)
#     while Queue:
#         current = Queue.popleft()
#         print(current)
#         for i in graph[current]:
#             if i not in visited1:
#                 Queue.append(i)
#                 visited1.add(i)


# visited = set()
# visited1 = set()
# graph = {}
# graph1 = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")
# add_edge("A","B")
# add_edge("B","C")
# add_edge("A","C")
# add_edge("B","D")
# add_edge("F","E")
# add_edge("F","G")
# add_edge("G","D")
# print(graph)
# DFS("A",visited,graph)
# # DFSiterative("D",graph)
# print("BFS")
# BFS("C",graph,visited1)


# for i in list (graph):
#     if i not in visited1:
#         print("Given graph is a disconnected graph")
#         break
# else:
#     print("Given graph is a connected graph")




# from collections import deque
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []
#         graph1[v] = []

# def add_edge(v1,v2):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append(v2)
#         graph[v2].append(v1)
#         graph1[v2].append(v1)
#         graph1[v1].append(v2)


# def DFS(node,visited,graph):
#     if node not in graph:
#         print("Node is not present in the graph")
#         return
#     if node not in visited:
#         print(node)
#         visited.add(node)
#         for i in graph[node]:
#             DFS(i,visited,graph)


# def BFS(node,graph,visited1):
#     if node not in graph:
#         print(node,"is not present in the graph")
#         return
#     Queue = deque()
#     Queue.append(node)
#     visited1.add(node)
#     while Queue:
#         current = Queue.popleft()
#         print(current)
#         for i in graph[current]:
#             if i not in visited1:
#                 Queue.append(i)
#                 visited1.add(i)

# def Shortest_Path(graph,node,target):
#     if node not in graph:
#         print(node,"not in graph!") 
#     elif target not in graph:
#         print(target,"not in graph!")
#     else:
#         visited = {}
#         Queue = deque()
#         visited[node] = None
#         Queue.append(node)
#         while Queue:
#             current = Queue.popleft()
#             if current == target:
#                 path = []
#                 while current:
#                     path.append(current)
#                     current = visited[current]
#                 return path[::-1]
#             for i in graph[current]:
#                 if i not in visited:
#                     visited[i] = current
#                     Queue.append(i)



# visited = set()
# visited1 = set()
# graph = {}
# graph1 = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")
# add_edge("A","B")
# add_edge("B","C")
# add_edge("A","C")
# add_edge("B","D")
# add_edge("F","E")
# add_edge("F","G")
# add_edge("G","D")
# print(graph)
# DFS("A",visited,graph)
# # DFSiterative("D",graph)
# print("BFS")
# BFS("C",graph,visited1)


# for i in list (graph):
#     if i not in visited1:
#         print("Given graph is a disconnected graph")
#         break
# else:
#     BFS("D",graph1,visited1)
#     if visited1 == visited:
#         print("Given graph is a connected graph")
#     else:
#         print("Given graph is a disconnected graph")




# from collections import deque
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []
#         # graph1[v] = []

# def add_edge(v1,v2):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append(v2)
#         graph[v2].append(v1)
#         # graph1[v2].append(v1)
#         # graph1[v1].append(v2)


# def Shortest_Path(graph,node,target):
#     if node not in graph:
#         print(node,"not in graph!") 
#     elif target not in graph:
#         print(target,"not in graph!")
#     else:
#         visited = {}
#         Queue = deque()
#         visited[node] = None
#         Queue.append(node)
#         while Queue:
#             current = Queue.popleft()
#             if current == target:
#                 path = []
#                 while current:
#                     path.append(current)
#                     current = visited[current]
#                 return path[::-1]
#             for i in graph[current]:
#                 if i not in visited:
#                     visited[i] = current
#                     Queue.append(i)

# graph = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")
# add_edge("A","B")
# add_edge("B","C")
# add_edge("A","C")
# add_edge("B","D")
# add_edge("F","E")
# add_edge("F","G")
# add_edge("G","D")
# print(graph)

# result = Shortest_Path(graph,"A","I")
# print("shortest path is:",result)
# # print(Shortest_Path(graph,"A","E"))





# from collections import deque
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []
#         # graph1[v] = []

# def add_edge(v1,v2):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append(v2)
#         graph[v2].append(v1)
#         # graph1[v2].append(v1)
#         # graph1[v1].append(v2)


# def BFS(node,visited,graph):
#     if node not in graph:
#         print(node,"is not present in graph")
#         return
#     Queue = deque()
#     parent = {node:None}
#     Queue.append(node)
#     visited.add(node)
#     while Queue:
#         current = Queue.popleft()
#         for i in graph[current]:
#             if i not in visited:
#                 parent[i] = current
#                 Queue.append(i)
#                 visited.add(i)
#             elif parent[current] != i:
#                 return True
#     return False

# visited = set()
# graph = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")
# add_edge("A","B")
# add_edge("B","C")
# add_edge("A","C")
# add_edge("B","D")
# add_edge("F","E")
# add_edge("F","G")
# add_edge("G","D")
# print(graph)

# if BFS("A",visited,graph):
#     print("Cycle is detected in the graph")
# else:
#     print("No Cycle is detected in the graph")




# import heapq
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []

# def add_edge(v1,v2,cost):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append([v2,cost])
#         graph[v2].append([v1,cost])


# def dijkstra(graph,start):
#     distance = {item:float("inf") for item in graph}
#     distance[start] = 0
#     Queue = [(0,start)]

#     heapq.heappop(Queue)

#     while Queue:
#         current_distance,current_node = heapq.heappop(Queue)
#         for node,weight in graph[current_node]:
#             new_distance = current_distance + weight
#             if new_distance < distance[node]:
#                 distance[node] = new_distance
#                 heapq.heappush(Queue,(new_distance,node))
#     return distance




# # visited = set()
# graph = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")

# add_edge("A","B",1)
# add_edge("B","C",4)
# add_edge("A","C",3)
# add_edge("B","D",7)
# add_edge("F","C",2)
# add_edge("F","G",5)
# add_edge("G","D",9)

# print(graph)

# print(dijkstra(graph,"A"))




# import heapq
# Queue = []

# heapq.heappush(Queue,(3,"task1"))
# heapq.heappush(Queue,(1,"task2"))
# heapq.heappush(Queue,(2,"task3"))


# print(heapq.heappop(Queue))
# print(heapq.heappop(Queue))
# print(heapq.heappop(Queue))



# import heapq
# def add_node(v):
#     if v in graph:
#         print(v, "is already present in graph")
#     else:
#         graph[v] = []

# def add_edge(v1,v2,cost):
#     if v1 not in graph:
#         print(v1, "is not present in the graph")
#     elif v2 not in graph:
#         print(v2, "is not present in the graph")
#     else:
#         #list1 = [v2,cost]
#         #list2 = [v1,cost]
#         graph[v1].append([v2,cost])
#         graph[v2].append([v1,cost])


# def dijkstra(graph,start):
#     if start not in graph:
#         print(start,"not in graph!")
#         return
#     distance = {item:float("inf") for item in graph}
#     distance[start] = 0
#     Queue = [(0,start)]

#     heapq.heappop(Queue)

#     while Queue:
#         current_distance,current_node = heapq.heappop(Queue)
#         if current_distance > distance[current_node]:
#             continue
#         for node,weight in graph[current_node]:
#             new_distance = current_distance + weight
#             if new_distance < distance[node]:
#                 distance[node] = new_distance
#                 heapq.heappush(Queue,(new_distance,node))
#     return distance




# # visited = set()
# graph = {}
# add_node("A")
# add_node("B")
# add_node("C")
# add_node("D")
# add_node("E")
# add_node("F")
# add_node("G")
# # add_node("K")

# add_edge("A","B",1)
# add_edge("B","C",4)
# add_edge("A","C",3)
# add_edge("B","D",7)
# add_edge("F","C",2)
# add_edge("F","G",5)
# add_edge("G","D",9)

# print(graph)

# print(dijkstra(graph,"K"))


import heapq
def add_node(v):
    if v in graph:
        print(v, "is already present in graph")
    else:
        graph[v] = []

def add_edge(v1,v2,cost):
    if v1 not in graph:
        print(v1, "is not present in the graph")
    elif v2 not in graph:
        print(v2, "is not present in the graph")
    else:
        #list1 = [v2,cost]
        #list2 = [v1,cost]
        graph[v1].append([v2,cost])
        graph[v2].append([v1,cost])


def dijkstra(graph,start):
    if start not in graph:
        print(start,"not in graph!")
        return
    distance = {item:float("inf") for item in graph}
    distance[start] = 0
    Queue = [(0,start)]

    while Queue:
        current_distance,current_node = heapq.heappop(Queue)
        if current_distance > distance[current_node]:
            continue
        for node,weight in graph[current_node]:
            new_distance = current_distance + weight
            if new_distance < distance[node]:
                distance[node] = new_distance
                heapq.heappush(Queue,(new_distance,node))
    return distance




# visited = set()
graph = {}
add_node("A")
add_node("B")
add_node("C")
add_node("D")
add_node("E")
add_node("F")
add_node("G")
# add_node("K")

add_edge("A","B",1)
add_edge("B","C",4)
add_edge("A","C",3)
add_edge("B","E",2)
add_edge("B","D",7)
add_edge("F","C",2)
add_edge("F","G",5)
add_edge("G","D",9)

print(graph)

shortest_distance = dijkstra(graph,"A")

if shortest_distance is not None:
    for i in shortest_distance:
        print("shortest distance from A to ",i,"is:",shortest_distance[i])
    else:
        print("None")


def dijkstra(graph,start):
    if start not in graph:
        print(start,"not in graph!")
        return
    distance = {item:float("inf") for item in graph}
    distance[start] = 0
    Queue = [(0,start)]

    while Queue:
        current_distance,current_node = heapq.heappop(Queue)
        if current_distance > distance[current_node]:
            continue
        for node,weight in graph[current_node]:
            new_distance = current_distance + weight
            if new_distance < distance[node]:
                distance[node] = new_distance
                heapq.heappush(Queue,(new_distance,node))
    return distance




# visited = set()
graph = {}
add_node("A")
add_node("B")
add_node("C")
add_node("D")
add_node("E")
add_node("F")
add_node("G")
# add_node("K")

add_edge("A","B",1)
add_edge("B","C",4)
add_edge("A","C",3)
add_edge("B","E",2)
add_edge("B","D",7)
add_edge("F","C",2)
add_edge("F","G",5)
add_edge("G","D",9)


Source = "A"
end = "I"

if source not in graph:
    print(source,"not in graph")
elif end not in graph:
    print(end,"not in graph")
else:
    smadijkstra(graph,source)