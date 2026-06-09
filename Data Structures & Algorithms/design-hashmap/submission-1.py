class MyHashMap:

    def __init__(self):
        self._hash = [False]*1000001

    def put(self, key: int, value: int) -> None:
        self._hash[key] = value

    def get(self, key: int) -> int:
        if self._hash[key] is False:
            return -1
        return self._hash[key]
        

    def remove(self, key: int) -> None:
        self._hash[key] = False


# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)