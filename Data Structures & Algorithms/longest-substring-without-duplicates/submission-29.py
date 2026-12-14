class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        chars = set()
        max_len = 0
        for right, char in enumerate(s):
            while char in chars and left < right:
                chars.discard(s[left])
                left += 1
            chars.add(char)
            max_len = max(max_len, right - left + 1)
        return max_len
                    