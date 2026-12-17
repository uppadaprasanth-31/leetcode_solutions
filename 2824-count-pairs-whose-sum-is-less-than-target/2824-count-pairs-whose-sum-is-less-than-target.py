class Solution(object):
    def countPairs(self, nums, target):
        nums=sorted(nums)
        total=0
        count=0
        right=len(nums)-1
        left=0
        while left<right:
            total=nums[right]+nums[left]
            if total<target:
                count+=right-left
                left+=1
            else:
                right-=1
        return count
