# Appproach 4: Bucket-Sort

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq: dict[int, int] = {}
        length: int = 0
        result: list[int] = []

        # Put the frequency in freq map dict and count the num of items in num list
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
            length =  length + 1
        
        # Create a bucket as list of N lists, where N is total items in num list
        # This N signifies the maximum freq that a num can have
        # i.e. never greater than the total number of nums itself
        bucket: list[list[int]] = [[] for _ in range(length)]

        # Put nums in buckets based on their frequency
        # ex: The num with freq f goes in bucket f-1
        for n,f in freq.items():
            bucket[f-1].append(n)

        # Create a new result list with items of bucket being added in reverse
        # Ordered from Bucket with largest N to 1 (Num with largest freq with lowest)
        for nums_in_bucket in range(length-1, -1, -1):
            result.extend(bucket[nums_in_bucket])

        # Return firsk K items from this list
        return result[:k]

