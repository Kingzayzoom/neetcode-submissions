class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sum = []
        dic = {}
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in dic:
                sum.append(dic[complement])
                sum.append(i)
                return sum

            
            else:
                dic[nums[i]] = i

    

            
        
        