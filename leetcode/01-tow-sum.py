from collections import defaultdict
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        number_map = {}
        
        for i, num in enumerate(nums):
            complement = target - num
            # do not have to check for number_map.keys()
            # it automatically does that - you stoooooopid
            if complement in number_map:
                return [number_map[complement], i]
            number_map[num]=i
        return [] # No solution found
                
            

sol = Solution()

nums = [3,2,4]
target = 6

result = sol.twoSum(nums, target)
print(result)