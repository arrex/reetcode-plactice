import heapq
from collections import Counter


class Solution1:
    """
    Intuition:
        Build a frequency counter. Use this freq counter to build a max
        heap keyed on frequency. Then, repeatedly pop k times to find
        the k most frequent elmts.

    Runtime:
        O(n) to build the freq counter.

        O(n) to build the max heap.

        O(k log n) to pop k times from the max heap with O(log n) cost
        for each pop.

        Overall, O(n + k log n) runtime.

    Memory:
        O(n) for the freq counter.

        O(n) for the max heap.

        Overall, O(n) space.
    """

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        freq = Counter(nums)

        # build max heap
        heap = [(f, n) for n, f in freq.items()]
        heapq.heapify_max(heap)

        # pop k most freq elmts
        res = []
        for _ in range(k):
            _, f = heapq.heappop_max(heap)
            res.append(f)

        return res


class Solution2:
    """
    Intuition:
        Same as Solution1. Cheeky one-liner.

    Runtime:
        Same as Solution1.

    Memory:
        Same as Solution1.
    """

    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        return heapq.nlargest(k, freq := Counter(nums), key=freq.get)
