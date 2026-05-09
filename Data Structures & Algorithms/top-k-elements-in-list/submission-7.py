class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_set={}
        heap=[]
        for i in range(len(nums)):
            if nums[i] not in hash_set:
                hash_set[nums[i]]=1
            else:
                hash_set[nums[i]]+=1    

        for num in hash_set.keys():
            heapq.heappush(heap,(hash_set[num],num))
            if len(heap)>k:
                heapq.heappop(heap)
        res=[]
        for i in range(k):
            res.append(heap[i][1])        
        return res        
       