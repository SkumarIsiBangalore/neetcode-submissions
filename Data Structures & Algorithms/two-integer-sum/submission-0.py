class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        consugate_store={}

        for i in range(len(nums)):
            if nums[i] in consugate_store:
                return [consugate_store[nums[i]],i]
            consugate_store[(target-nums[i])]=i
        return None