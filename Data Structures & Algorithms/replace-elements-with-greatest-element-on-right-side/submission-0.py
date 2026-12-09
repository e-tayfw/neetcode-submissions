class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        ans = [0] * n
        rightMax = -1
        for i in range(n - 1, -1, -1): # start from last element
            ans[i] = rightMax # goes first, last element suppose to be -1
            rightMax = max(rightMax, arr[i])
        return ans
        