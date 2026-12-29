# Naive O(N) solution
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product: int =  1
        zero_count: int = 0

        # Find the product of all numbers in the nums list
        for num in nums:
            if num == 0:
                zero_count = zero_count + 1
            else:
                product = product * num # Product of all numbers except any zeros in the list

        if zero_count == 0:
            output = [int(product / n) for n in nums]
        elif zero_count == 1:
            output = [product if n == 0 else 0 for n in nums]
        else:
            output = [0 for n in nums]

        return output