class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        sizelist = len(nums)
        for i in range(sizelist):
            for j in range(i+1,sizelist):
                if (nums[i]+nums[j] == target):
                    return [i, j]
                     
nums = [3,2,4]
target = 6
s = Solution()
print(s.twoSum(nums, target))