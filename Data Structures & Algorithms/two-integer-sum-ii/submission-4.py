class Solution:
    def twoSum(self, nums: List[int], k: int) -> List[int]:
        for i in range(len(nums)):
            j=i+1
            while j<len(nums):
                if nums[i] + nums[j]==k:
                    print(nums[i],nums[j])
                    return [i+1,j+1]
                else:
                    # print(nums[i],nums[j])
                    j+=1
