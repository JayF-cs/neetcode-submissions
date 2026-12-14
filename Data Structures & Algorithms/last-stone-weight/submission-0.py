class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-s for s in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:
            stone1 = heapq.heappop(stones)
            stone2 = heapq.heappop(stones)
            
            if abs(stone1) > abs(stone2):
                heapq.heappush(stones, abs(stone2) - abs(stone1))

        return abs(heapq.heappop(stones)) if stones else 0