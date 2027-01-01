class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        dup = x
        rev = 0
        
        if x < 0:
            return False

        while x > 0:
            last_digit = x % 10
            x = x // 10
            rev = (rev * 10) + last_digit    

        return rev == dup
                      

    def main():
        sol = Solution()
        sol.reverse(x)        
