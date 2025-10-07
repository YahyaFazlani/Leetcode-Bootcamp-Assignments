from typing import List

class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix_products = [1] * n
        suffix_products = [1] * n
        res = [0] * n

        for i in range(1, n):
            prefix_products[i] = nums[i-1] * prefix_products[i-1]

        for i in reversed(range(n-1)):
            suffix_products[i] = nums[i+1] * suffix_products[i+1]

        for i in range(n):
            res[i] = prefix_products[i] * suffix_products[i]

        return res
