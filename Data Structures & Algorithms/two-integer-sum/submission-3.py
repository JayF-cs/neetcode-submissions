class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        hm = {}

        for i in range(len(nums)):
            val = hm.get(target - nums[i])
            if val != None:
                return [val, i]
            else:
                hm[nums[i]] = i

        return []