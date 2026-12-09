class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        res = 0
        consecutive = 0
        for i in range(0, len(nums)):
            if nums[i] == 1:
                consecutive += 1
                res = max(consecutive, res)
            else:
                consecutive = 0
        return res

                

        