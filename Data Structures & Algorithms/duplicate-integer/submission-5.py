class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        count = 0
        for i in mums:
            if i in nums:
                count += 1
        if count > 1:
            return True
        else: 
            return False
        