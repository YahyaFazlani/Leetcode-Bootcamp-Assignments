from typing import List
from collections import Counter


class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res = []
        len_p = len(p)
        len_s = len(s)

        if len_p > len_s:
            return res

        # Count characters in p and in the first window of s
        p_count = Counter(p)
        window_count = Counter(s[:len_p])

        # Check if the first window is an anagram
        if window_count == p_count:
            res.append(0)

        # Slide the window across s
        for i in range(len_p, len_s):
            # Add new character (right side)
            window_count[s[i]] += 1
            # Remove old character (left side)
            left_char = s[i - len_p]
            window_count[left_char] -= 1

            # Remove the key completely if its count is zero
            if window_count[left_char] == 0:
                del window_count[left_char]

            # Compare counts
            if window_count == p_count:
                res.append(i - len_p + 1)

        return res
