class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        dicList = {}
        response = []
        for st in strs:
            sort = "".join(sorted(st))
            dicList[sort] = st

        i = 0
        for st in strs:
            response.append([st])
            sAux = "".join(sorted(st))
            for k, v in dicList.items():
                if (k == sAux and v != st):
                    response[i].append(v)
            i+=1

        return response

         

        


        
strs = ["eat","tea","tan","ate","nat","bat"]
s = Solution()
print(s.groupAnagrams(strs))