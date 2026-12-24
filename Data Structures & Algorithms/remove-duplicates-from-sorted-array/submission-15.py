class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        seen = set()

        for number in nums: 
            if number not in seen: 
                seen.add(number)
            else: 
                pass

        nums[:] = sorted(list(seen))


        return len(nums)