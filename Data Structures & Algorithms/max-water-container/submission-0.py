class Solution:
    def maxArea(self, nums: List[int]) -> int:
        res=0
        left,right=0,len(nums)-1
        for i in range(len(nums)):
            while left<right:
                if nums[left]<nums[right]:
                    area=(right-left) * min(nums[left],nums[right])
                    left+=1
                else:
                    area=(right-left) * min(nums[left],nums[right])
                    right-=1
                res=max(res,area)
        return res                        

        