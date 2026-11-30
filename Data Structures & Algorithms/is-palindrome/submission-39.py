class Solution:
    def isPalindrome(self, s: str) -> bool:

        i = 0
        j = len(s) -1

        start = s[i]
        
        end = s[j]

        while i < j: 

            if s[i].isalnum() and s[j].isalnum(): 
                if s[i].lower() != s[j].lower(): 
                    return False
                else: 
                    i += 1
                    j -= 1
            elif s[i].isalnum() is False:
                i += 1 
            
            elif s[j].isalnum() is False:
                j -= 1

        return True

