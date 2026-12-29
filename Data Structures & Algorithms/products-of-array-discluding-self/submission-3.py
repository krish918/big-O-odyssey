# Naive O(N) solution
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product: int =  1
        zero_count: int = 0
        num_length: int = len(nums)

        # Setup the output array with length equal to input nums array
        output: List[int] = [0] * num_length

        # Find the product of all numbers in the nums list
        for num in nums:
            if num == 0:
                zero_count = zero_count + 1
            else:
                product = product * num     # Product of all numbers except any zeros in the list

        # Put the product of whole array except the current index into output array
        for i in range(num_length):
            if zero_count == 0:
                output[i] = int(product / nums[i])
            elif zero_count == 1 and nums[i] == 0:
                output[i] = product
                
        return output