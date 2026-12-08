# Approach 3: Min-Heap with Size K
#######################################
# We will create a min-heap of K elements only (using the values from freq dict).
# The root of min-heap (topmost item) will be the min element. 
# Once K items are added to min-heap, we only add new item if it is greater than the least element i.e. heap root.
# But once we put the new item into the heap, we pop the least element to keep the keep only K items in min-heap.
# This way, at the end of freq dict, we are left with largest K items.
#######################################
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq: dict[int, int] = {}
        min_heap: list[int] = []
        for num in nums:
            freq[num] = freq.get(num, 0) + 1            # In this dict - nums are keys, frequencies are values
        
        count: int = 0
        # Iterate through whole frequency list
        for num,fre in freq.items():
            # Check if total k items already in heap and the root item is less than current freq.
            if count == k and fre >= min_heap[0][0]:
                heapq.heappush(min_heap, (fre, num))    # Put the tuple of current num and its freq into the min-heap
                heapq.heappop(min_heap)                 # Remove the min item from min-heap
            
            # If total K items have not be pushed into min-heap
            elif count < k:
                heapq.heappush(min_heap, (fre, num))    # Push the tuple of current num and its freq into the min-heap
                count = count + 1                       # Increment the count of item in min-heap
        
        # Get the list of keys(nums) from the final min-heap
        result = [k for v, k in min_heap]
        return result
        
        