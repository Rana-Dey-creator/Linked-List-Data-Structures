class MinHeap:
    def __init__(self):
        self.heap = []

    def __len__(self):
        return len(self.heap)

    def __repr__(self):
        return str(self.heap)

    # 0(log n)
    def insert(self, key, value):
        self.heap.append((key, value))
        self._sift_up(len(self.heap)-1)

    # 0(1)
    def peek_min(self):
        if not self.heap:
            raise IndexError('Empty heap')
        return self.heap[0]

    # 0(log n)
    def extract_min(self):
        if not self.heap:
            raise IndexError('Empty heap')
        
        min_element = self.heap[0]
        last_element = self.heap.pop()

        if self.heap:
            self.heap[0] = last_element
            self._sift_down(0)

        return min_element

    # 0(n)
    def heapify(self, elements):
        self.heap = list (elements)

        for i in reversed (range(self._parent(len(self.heap) - 1) + 1)):
            self._sift_down(i)
    #(n)
    def meld(self, other_heap):
        combined_heap = self.heap + other_heap.heap
        self.heapify(combined_heap)

        other_heap.heap = []
    #(1)
    def  _parent(self, index):
        return (index - 1) // 2 if index != 0 else None
    
    #(1)
    def _left(self, index):
        left = 2 * index + 1
        return left if left < len(self.heap) else None
    #(1)
    def _right(self, index):
        right = 2 * index + 2
        return right if right < len(self.heap) else None
    #(log n)
    def _sift_up(self, index):
        parent_index = self._parent(index)

        while parent_index is not None and self.heap[index][0] < self.heap[parent_index][0]:
            self.heap[index], self.heap[parent_index] = self.heap[parent_index], self.heap[index]
            index = parent_index
            parent_index = self._parent(index)

    #(log n)
    def _sift_down(self, index):
        while True:
            smallest = index

            left = self._left(index)
            right = self._right(index)

            if left is not None and self.heap[left][0] < self.heap[smallest][0]:
                smallest = left

            if right is not None and self.heap[right][0] < self.heap[smallest][0]:
                smallest = right

            if smallest == index:
                break

            self.heap[index], self.heap[smallest] = self.heap[smallest], self.heap[index]
            index = smallest 


if __name__ =='__main__':
    min_heap = MinHeap()
    min_heap.heapify([[10,'10'], [9, '9'], [8, '8'], [7, '7'], [6, '6'], [5, '5'], [4, '4'], [3, '3'], [2, '2'], [1, '1'], [0, '0']])
    print(min_heap)

    import heapq
    mylist = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0]
    heapq.heapify(mylist)
    print(mylist)

    print(min_heap.extract_min())
    print(min_heap.extract_min())
    print(min_heap.extract_min())

    print(heapq.heappop(mylist))
    print(heapq.heappop(mylist))
    print(heapq.heappop(mylist))

min_heap.insert(2, '2')
print(min_heap)

heapq.heappush(mylist, 2)
print(mylist)

min_heap2 = MinHeap()
min_heap2.heapify([[5, '5'], [7, '7'], [2, '2']])
min_heap.meld(min_heap2)
print(min_heap)













# Heap_Amula 

import heapq
heap = []
heapq.heappush(heap,10)
heapq.heappush(heap,1)
heapq.heappush(heap,8)
heapq.heappush(heap,5)
heapq.heappush(heap,2)
heapq.heappush(heap,11)
heapq.heappush(heap,3)
# heapq.heappop(heap)
# heapq.heappop(heap)
# heapq.heappop(heap)
print(heap)




import heapq
list1 = [1,3,5,2,4,6]
heapq.heapify(list1)
heapq.heappushpop(list1,89)
heapq.heapreplace(list1,100)
print(list1)




import heapq
heap = [1,20,5,4,3,6,2]
# small = heapq.nsmallest(2,heap)
# small2 = heapq.nsmallest(4,heap)
heapq.heapify(heap)
small = heapq.nsmallest(2,heap)
small2 = heapq.nlargest(4,heap)
print(heap)
print(small)
print(small2)


import heapq
list1 = [(1,"ria"), (4,"sia"), (3,"gia")]
heapq.heapify(list1)
print(list1)

for i in range(len(list1)):
    print(heapq.heappop(list1))

