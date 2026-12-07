# Approach 2: Min-Heap
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_map: list[int, int] = {}
        max_heap: list[int] = []
        result: list[int] = []

        # Count Frequency of each number
        for num in nums:
            freq_map[num] = freq_map.get(num, 0) + 1

        # Push all the frequencies into a max heap.
        for num,freq in freq_map.items():
            heapq.heappush(max_heap, freq*-1)

        # Run a loop till K, Pop all root element from heap. 
        for i in range(k):
            # In each iteration till K, it pops the root(max item), giving us top K frequencies.
            max_freq = (heapq.heappop(max_heap)) * -1

            # Get the corresponding keys for the current top frequency (max item in heap)
            result.append(next((k for k,v in freq_map.items() if v == max_freq), None))
            # Delete the current frequency and its key from map, so that foe duplicate values same 
            # key is not selected everytime. This handles edge case for multiple same frequencies.
            del freq_map[result[-1]]

        return result
