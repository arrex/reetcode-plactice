from collections import deque


class MyStack:
    """
    Intuition:
        We can one queue as the primary queue and the other one as a secondary
        queue. The primary queue will hold all our elmts and the secondary is
        only needed to maintain LIFO ordering.

        We keep the last pushed elmt at the head of the queue to make popping
        and peeking efficient. To push a new elmt, we append it to the secondary
        queue, making it the new head. Then, we drain the primary and append to
        the secondary behind the new elmt and reassign it to the primary. This
        ensures that the last pushed elmt is sitting at the front and can be
        popped first.

    Runtime:
        __init__():
            O(1).

        push():
            O(n) to drain the primary and build the secondary.

        pop():
            O(1).

        top():
            O(1).

        empty():
            O(1).

    Memory:
        The queue based data structure takes up to O(n) space as it has to store
        a copy of each elmt. However, auxiliary space for each method is O(1).
    """

    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()

    def push(self, x: int) -> None:
        self.q2.append(x)

        while self.q1:
            self.q2.append(self.q1.popleft())

        self.q1, self.q2 = self.q2, self.q1

    def pop(self) -> int:
        return self.q1.popleft()

    def top(self) -> int:
        return self.q1[0]

    def empty(self) -> bool:
        return len(self.q1) == 0


# Your MyStack object will be instantiated and called as such:
# obj = MyStack()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.top()
# param_4 = obj.empty()
