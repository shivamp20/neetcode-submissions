class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix=[]
        postfix=[]
        output=[]

        for i in range(len(nums)):
            # print(i)
            if i>0:
                res=1
                while i != 0:
                    res=res*nums[i-1]
                    i=i-1
                prefix.append(res)    
            elif i==0:
                prefix.append(1)
        for i in range(len(nums)):
            if i<len(nums):
                res=1
                while i<len(nums)-1:
                    res=res*nums[i+1]
                    i=i+1
                postfix.append(res)
            elif i==len(nums)-1:
                res=1
                postfix.append(res)                
        for i in range(len(prefix)):
            output.append(prefix[i] * postfix[i])
        return output    

        