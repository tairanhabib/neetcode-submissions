class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        merged = [intervals[0]]

        for start, end in intervals[1:]:
            if start <= merged[-1][1]:                    # overlaps current group
                merged[-1][1] = max(merged[-1][1], end)   # extend it
            else:
                merged.append([start, end])               # start a new group

        return merged