class MyCircularQueue:
    # Array
    # T: O(1)
    # S: O(k)
    def __init__(self, k: int):
        self.capacity = k
        self.queue = [0] * k
        self.head_idx = 0 # the index of the first element
        self.count = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        tail_idx = (self.head_idx + self.count) % self.capacity
        self.queue[tail_idx] = value
        self.count += 1
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.head_idx = (self.head_idx + 1) % self.capacity
        self.count -= 1
        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1
        
        return self.queue[self.head_idx]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        tail_idx = (self.head_idx + self.count - 1) % self.capacity
        return self.queue[tail_idx]

    def isEmpty(self) -> bool:
        return self.count == 0

    def isFull(self) -> bool:
        return self.count == self.capacity


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()