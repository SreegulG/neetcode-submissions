class Node:
    def __init__(self,val):
        self.val = val
        self.next = None

class MyHashSet:

    def __init__(self):
        self._hashset = [None for _ in range(1000000)]

    def add(self, key: int) -> None:
        idx = key%1000000
        idx_val = self._hashset[idx]
        if not idx_val:
            self._hashset[idx] = Node(key)
            return
        curr = idx_val
        while curr.next:
            curr = curr.next
        curr.next = Node(key)

    def remove(self, key: int) -> None:
        idx = key%1000000
        if self.contains(idx):
            self._hashset[idx] = None
            

    def contains(self, key: int) -> bool:
        idx = key%1000000
        return bool(self._hashset[idx])


# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)