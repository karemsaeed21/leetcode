class Solution:
    def repeatedNTimes(self, nums: list[int]) -> int:
        nums1 = list(dict.fromkeys(nums))
        for i in nums1:
            if i in nums:
                nums.remove(i)

        return nums[0]
        