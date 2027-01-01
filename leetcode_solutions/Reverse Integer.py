class Solution(object):
    def reverse(self, x):
        """
        :type x: int
        :rtype: int
        """
        rev = 0
        is_negative = False
        INT_MAX = 2**31 - 1

        if x < 0:
            is_negative = True
            x = -x

        while x > 0:
            last_digit = x % 10
            x = x // 10

            if rev > (INT_MAX - last_digit) // 10:
                return 0

            rev = (rev * 10) + last_digit    

        if is_negative:
            rev = -rev

        return rev                

    def main():
        sol = Solution()
        sol.reverse(x)        
