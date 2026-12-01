class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        freq = {}

        for num in nums: 
            freq[num] = freq.get(num, 0) + 1

        #create a list where at each index we have the nums with that frequency

        freq_list = [[] for _ in range(len(nums)+1)]

        for num, count in freq.items(): 
            freq_list[count].append(num)

        result = []

        for count in range(len(freq_list) - 1, 0, -1): 
            for num in freq_list[count]:
                result.append(num)

            if len(result) == k:
                return result 