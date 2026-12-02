class Solution:
    def sumDecoded(self, nums: list[int]) -> int:
        MOD = 10**9 + 7
        ans = 0
        for num in nums:
            width = num%10
            Di = floor(num/10)
            s = str(Di)
            Xi = int(s[:width])
            Yi = int(s[-(len(s)-width):])
            summ = pow(Xi, Yi, MOD)
            ans = (ans + summ) % MOD                
        return ans