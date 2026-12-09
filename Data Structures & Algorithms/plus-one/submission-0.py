class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # 9 9 9
        digits[-1] += 1
        carry = False
        if digits[-1] // 10 == 1:
            digits[-1] = 0
            carry = True
        i = len(digits)-2
        while carry:
            if i == -1:
                digits.insert(0, 1)
                return digits
            digits[i] += 1
            if digits[i] // 10 == 0:
                carry = False
            else:
                digits[i] = 0
            i -= 1
        return digits