class Solution:
    def isPalindrome(self, s: str) -> bool:
        # reversing two pointer
        result = "".join(c.lower() for c in s if c.isalnum())
        start = 0
        end = len(result) -1
        while start <= end:
            if result[start] != result[end]:
                return False
            else:
                start +=1
                end -= 1
        return True
        

