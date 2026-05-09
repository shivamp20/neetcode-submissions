class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        sorted_str=''.join(sorted(s1))

        m=len(s1)

        if m>len(s2):
            return False
        for i in range(len(s2)-m+1):
            window=s2[i:i+m]
            if ''.join(sorted(window))==sorted_str:
                return True
        return False            
        