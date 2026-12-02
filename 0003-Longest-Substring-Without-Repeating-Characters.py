# 0003. Longest Substring Without Repeating Characters
# Difficulty: Medium
# Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/description/
# Approach: Sliding Window
# Time: O(n) | Space: O(min(m,n)) where m is the size of the character set
# solved by sliding window technique


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen = set()

        left = 0

        maxLength = 0

        for right in range(len(s)):

            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            maxLength = max(maxLength, right - left + 1)

        return maxLength