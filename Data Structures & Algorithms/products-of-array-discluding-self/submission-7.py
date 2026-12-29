# O(N) solution without using division operation
# Uses Prefix sum concept by using Prefix product and suffix product 
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        num_len: int = len(nums)
        
        prefix_prod: List[int] = [None] * num_len
        suffix_prod: List[int] = [None] * num_len
        output: List[int] = [None] * num_len

        # Product of all elements upto an index i from 0
        prod: int = 1
        for i in range(num_len):
            prod = prod * nums[i]
            prefix_prod[i] = prod
        
        # Product of all elements upto on index i from last idx of array
        prod = 1
        for i in reversed(range(num_len)):
            prod = prod * nums[i]
            suffix_prod[i] = prod
        
        # finally putting the product of all elements in an array except current idx i
        for i in range(1, num_len-1):
            output[i] = prefix_prod[i-1] * suffix_prod[i+1]
        
        output[0] = suffix_prod[1]
        output[num_len-1] = prefix_prod[num_len-2]
        
        return output

