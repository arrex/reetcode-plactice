import heapq
from math import sqrt
from typing import List


class Solution1:
    """
    Intuition:
        Use a max heap to track distances. Since we have
        a max heap, the point with the highest distance
        will be at the root. Thus, if we need to evict,
        we can simply just pop the root.

    Runtime:
        Each point processed once, push/pop operations take
        O(log k) time. Overall O(n log k) time.

        Since k < n, it would be more advantageous if we can
        apply the log factor on n instead of k. O(k log n)
        runtime is possible with a min-heap.

    Memory:
        O(k) for the heap.
    """

    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        maxHeap = []

        for x, y in points:
            dist = -sqrt(x**2 + y**2)
            heapq.heappush(maxHeap, (dist, [x, y]))

            # need to evict
            if len(maxHeap) > k:
                heapq.heappop(maxHeap)

        return [p for _, p in maxHeap]


class Solution2:
    """
    Intuition:
        Instead of bounding the heap at size k, we just heapify all the
        points which takes O(n) time.

        Also, notice how we can save a sqrt() calculation on all points.

    Runtime:
        O(n) to build the heap.

        O(k log n) to pop the k closest points.

        Overall, O(k log n).

    Memory:
        O(n) for the heap.
    """

    def kClosest(self, points: list[list[int]], k: int) -> list[list[int]]:
        heap = [(x**2 + y**2, x, y) for x, y in points]
        heapq.heapify(heap)

        res = []
        for _ in range(k):
            _, x, y = heapq.heappop(heap)
            res.append([x, y])

        return res
