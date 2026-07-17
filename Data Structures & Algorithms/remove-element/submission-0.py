class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        j=0
        l=len(nums)
        for i in range(l-1,-1,-1):
            if nums[i]==val:
                nums.remove(val)
                j+=1
        return l-j
        
            


        