class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # hashTable with one table
        if len(s) != len(t):
            return False
        

        countCommon= [0] * 26

        for i in range(len(s)):
            countCommon[ord(s[i] )- ord('a')] +=1
            countCommon[ord(t[i]) - ord('a')] -=1

        for element in countCommon:
            if element != 0:
                return False
        
        return True
        

            
