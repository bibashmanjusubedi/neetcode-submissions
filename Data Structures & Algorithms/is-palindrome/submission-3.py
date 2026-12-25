class Solution:
    def isPalindrome(self, s: str) -> bool:
        # reversing using slicing and indexing
        result = "".join(c.lower() for c in s if c.isalnum())
        if result == result[::-1]:
            return True
        else:
            return False
        

