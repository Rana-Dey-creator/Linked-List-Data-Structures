class HashMap:
    def __init__(self, capacity):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]
        # 0(1) - constnt time
    def __len__(self):
        return self.size

    # Average: 0(1) - constant time
    # Worst: 0(n) - linear time
    # Depends on the quality of the hash function
    def __contains__(self, key):
        index = self._hash_function(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return True
            
        return False
    
    # Average: 0(1) - constant time
    # Worst: 0(n) - linear time
    # Depends on the quality of the hash function
    def put(self, key, value):
        index = self._hash_function(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                break
        else:
            bucket.append((key, value))
            self.size += 1

    # Average: 0(1) - constant time
    # Worst: 0(n) - linear time
    # Depends on the quality of the hash function
    def get(self, key):
        index = self._hash_function(key)
        bucket = self.buckets[index]

        for k, v in bucket:
            if k == key:
                return v
            
        raise KeyError('Key not found')
        
    # Average: 0(1) - constant time
    # Worst: 0(n) - linear time
    # Depends on the quality of the hash function
    def remove(self, key):
        index = self._hash_function(key)
        bucket = self.buckets[index]

        for i, (k, v) in enumerate(bucket):
            if k == key:
                del bucket[i]
                self.size -= 1
                break
        else:
            raise KeyError('Key not found')
            
    # 0(n) - linear time
    def keys(self):
        return[k for bucket in self.buckets for k, _ in bucket]
    
    # 0(n) - linear time
    def values(self):
        return [v for bucket in self.buckets for _, v in bucket]
    
    # 0(n) - linear time
    def items(self):
        return [(k, v) for bucket in self.buckets for k, v in bucket]

    # 0(k) - linear time in key length
    def _hash_function(self, key):
        key_string = str(key)
        hash_result = 0
        for c in key_string:
            hash_result = (hash_result * 31 + ord(c)) % self.capacity
        return hash_result


if __name__ == '__main__':
    # hash_map = HashMap(26)
    # hash_map.put('name', 'Mike')
    # hash_map.put('age', 30)
    # hash_map.put('job', 'Programmer')
    
    # print(hash_map.items())
    # print(hash_map.buckets)

    import uuid
    import matplotlib.pyplot as plt

    hash_map = HashMap(50)

    for _ in range(100):
        hash_map.put(uuid.uuid4(), 'some_value')

    x = []
    y = []

    for i, bucket in enumerate(hash_map.buckets):
        x.append(i)
        y.append(len(bucket))

    plt.bar(x, y)
    plt.show() 

