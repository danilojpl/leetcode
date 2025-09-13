class Solution(object):
    def maxFreqSum(self, s):
        vowels = ['a', 'e','i','o','u']
        letters = {}
        vowelsNumber = 0
        consonantsNumber = 0

        for letter in s:
            if(letter in letters):
                letters[letter] = letters[letter]+1
            else:
                letters[letter] = 1

        for i in letters:
            if (i in vowels):
                if(letters[i] > vowelsNumber):
                    vowelsNumber = letters[i]
            else:
                if(letters[i] > consonantsNumber):
                    consonantsNumber= letters[i]


        if (consonantsNumber == 0 and vowelsNumber == 0):
            return 0
        
        return consonantsNumber+vowelsNumber



text = "og"
solution = Solution()

print(solution.maxFreqSum(text))