class MyCircularQueue:
    """
    Intuition:
        Same implementation idea as a circular buffer. A naive approach would be
        to shift each element everytime we dequeue, but that adds a lot of overhead.
        To make things efficient, we only keep track of a start ix representing
        the head of the queue and process elements relative to the start ix instead.
        This approach requires no shifting and constant time bookeeping of the start
        ix.

    Runtime:
        Every method runs in O(1) time.

    Memory:
        The buffer contains up to O(k) elements, but each method takes O(1)
        auxiliary space.
    """

    def __init__(self, k: int):
        self.cap = k
        self.buf = [0] * k

        self.startIx = 0
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False

        dest = (self.startIx + self.size) % self.cap
        self.buf[dest] = value
        self.size += 1

        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False

        self.startIx = (self.startIx + 1) % self.cap
        self.size -= 1

        return True

    def Front(self) -> int:
        if self.isEmpty():
            return -1

        return self.buf[self.startIx]

    def Rear(self) -> int:
        if self.isEmpty():
            return -1

        tail = (self.startIx + self.size - 1) % self.cap
        return self.buf[tail]

    def isEmpty(self) -> bool:
        return self.size == 0

    def isFull(self) -> bool:
        return self.size == self.cap


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()
