class Solution:
    def appealSum(self, s: str) -> int:
        
        def get_total(size):
            ans = 0
            for i in range(size):
                ans += (i + 1) * (size - i)
            
            return ans

        total = get_total(len(s))

        positions = [[] for i in range(26)]

        for i, ch in enumerate(s):
            positions[ord(ch) - 97].append(i)
        
        deductions = 0
        for i in range(26):
            for j in range(len(positions[i]) - 1):
                left = positions[i][j]
                right = positions[i][j+1]

                prefix_ways = left + 1
                suffix_ways = len(s) - right

                deductions += prefix_ways * suffix_ways
        
        return total - deductions

        

        