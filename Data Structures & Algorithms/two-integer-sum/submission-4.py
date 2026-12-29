class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        output = []
        seen = {}
        for i, num in enumerate(nums):
            complement = target - num
            if complement in seen:
                
                output.append(seen[complement])
                output.append(i)
            seen[num] = i
        return output

        