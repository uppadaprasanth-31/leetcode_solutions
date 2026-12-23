class Solution(object):
    def isPalindrome(self, x):
        if x<0:
            return False       
        return int(str(x)[::-1])==x

    