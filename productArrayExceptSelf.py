class Solution(object):
    def productExceptSelf(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        prefix = []
        sufix = []
        response= []
        p = 1
        if(len(nums) == 0):
            return []

        for n in nums:
            p*=n
            prefix.append(p)
        
        s = 1
        i = len(nums)-1
        while i>=0:
            s*=nums[i]
            sufix.append(s)
            i-=1

        j = len(nums)-1
        for n in range(len(nums)):
            j-=1
            p =  1 if n-1 < 0   else  prefix[n-1]
            s = 1 if j<0  else sufix[j]
            
            response.append(p*s)

        return response



nums = [1,2,3,4]

s = Solution()
print(s.productExceptSelf(nums))