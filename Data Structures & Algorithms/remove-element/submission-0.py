class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        n = len(nums) # keep track of k, traverse from the right
        i = 0 # index traversal, traverse from the left
        while i < n:
            if nums[i] == val:
                n -= 1 # remove one from the final k value, left pointer shifts back
                nums[i] = nums[n] # unwanted value will be overwritten
            else:
                i += 1 # if its okay continue traversing right
        return n


        