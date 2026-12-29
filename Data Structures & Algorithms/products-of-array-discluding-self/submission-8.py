# O(N) solution without using division operation
# Uses Prefix sum concept by using Prefix product and suffix product 
# Better Version - Prefix and suffix array excludes the num at current index. 
# This inherently gives us the required product without the num at current index.
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_len: int = len(nums)
        
        prefix_prod: List[int] = [None] * num_len
        suffix_prod: List[int] = [None] * num_len
        output: List[int] = [None] * num_len

        # Prefix array is created for product of nums till current index, exluding the index
        prod: int = 1
        for i in range(num_len):
            prefix_prod[i] = prod
            prod = prod * nums[i]
        
        # Suffix array is created for product of nums from end till the current index, excluding the index
        prod = 1
        for i in reversed(range(num_len)):
            suffix_prod[i] = prod
            prod = prod * nums[i]
        
        # Combining the prefix and suffix product of an item at an index gives us the product of all nums except the num at current index
        for i in range(num_len):
            output[i] = prefix_prod[i] * suffix_prod[i]
        
        return output

