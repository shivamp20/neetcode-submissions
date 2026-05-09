class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap={}
        for i in range(len(nums)):
            diff=target-nums[i]
            if diff in hashmap:
                if i>hashmap[diff]:
                    return [hashmap[diff]+1,i+1]
                else:
                    return [i+1,hashmap[diff]+1]
            # return [i,hashmap[diff]]
            hashmap[nums[i]]=i 