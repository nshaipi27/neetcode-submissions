class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        counts = defaultdict(int)
        heap = []
        for num in nums:
            counts[num] -= 1
        for key, val in counts.items():
            heap.append((val, key))

        heapq.heapify(heap)

        while len(res) < k:
            res.append(heapq.heappop(heap)[1])
        return res
