class Solution:
    def findMaxConsecutiveOnes(self, nums):
        current_count=0
        max_streak=0
        for n in nums:
            if n==1:
                current_count+=1
                if current_count>max_streak:
                    max_streak=current_count
                
            else:
                current_count=0
                
                
            
        return max_streak


        