class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        dic = dict()

        for i in range(len(nums)):
            complement = target-nums[i]
            if(complement in dic):
                return [dic[complement], i]
            else:
                dic[nums[i]] = i

                     
nums = [3,2,4]
target = 6
s = Solution()
print(s.twoSum(nums, target))