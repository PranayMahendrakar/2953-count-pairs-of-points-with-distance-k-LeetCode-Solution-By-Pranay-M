class Solution:
    def countPairs(self, coordinates: List[List[int]], k: int) -> int:
        count = Counter()
        result = 0
        
        for x, y in coordinates:
            for i in range(k + 1):
                x2 = x ^ i
                y2 = y ^ (k - i)
                result += count[(x2, y2)]
            count[(x, y)] += 1
        
        return result