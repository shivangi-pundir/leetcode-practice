class Solution(object):
    def maxProfit(self, n, edges, score):
        need = [0] * n
        for u, v in edges:
            need[v] |= (1 << u)
        size = 1 << n
        dp = [-1] * size
        dp[0] = 0
        for mask in range(size):
            if dp[mask] == -1:
                continue
            position = bin(mask).count('1') + 1
            remaining = (size - 1) ^ mask
            while remaining:
                bit = remaining & -remaining
                node = bit.bit_length() - 1
                if (mask & need[node]) == need[node]:
                    new_mask = mask | bit
                    profit = dp[mask] + score[node] * position
                    dp[new_mask] = max(
                        dp[new_mask],
                        profit
                    )
                remaining -= bit
        return dp[-1]
        
