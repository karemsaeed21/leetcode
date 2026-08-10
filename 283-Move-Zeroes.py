class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        zeron = nums.count(0)
        nums[:] = [x for x in nums if x != 0]
        for i in range(zeron):
            nums.append(0)