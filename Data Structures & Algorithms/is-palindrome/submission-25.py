class Solution:
    def isPalindrome(self, s: str) -> bool:

        specialCount = 0
        for c in s:
            if not c.isalnum():
                specialCount += 1
        if specialCount == len(s):
            return True

        count = 1

        if len(s) == 1:
            return True

        for i in range(math.ceil(len(s)/2)):
            
            while not s[len(s) - count].isalnum():
                count += 1

            #print(s[len(s) - count])
            if s[i].isalnum():
                print (s[i], s[len(s) - count])
                if s[i].lower() != s[len(s) - count].lower():
                    return False
            else:
                continue
            
            count += 1
        return True