class Solution:
    def isHappy(self, n: int) -> bool:
        def digitSquareSum(n: int) -> int:
            total = 0

            while n:
                digit = n % 10
                total += digit * digit
                n //= 10

            return total

        slow = fast = n

        while True:
            slow = digitSquareSum(slow)

            fast = digitSquareSum(fast)
            fast = digitSquareSum(fast)

            if slow == fast:
                break

        return slow == 1
