class Solution:
    def trap(self, height: List[int]) -> int:
        def left_max(h,n):
            res= [0]*n
            for i in range(n):
                if i==0:
                    res[i]=h[i]
                else:
                    res[i]= max(res[i-1],h[i])
            return res
        def right_max(h,n):
            res=[0]*n

            for i in range(n-1,-1,-1):
                if i==n-1:
                    res[i]= h[i]
                else:
                    res[i] = max(res[i+1],h[i])
            return res                            
        sum=0
        n=len(height)
        left_max=left_max(height,n)
        right_max=right_max(height,n)
        for i in range(len(height)):
            h=min(left_max[i],right_max[i]) - height[i]

            sum+=h
        return sum    