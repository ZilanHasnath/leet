from typing import List
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        prefix = strs[0]

        for words in strs[1:]:
            while not words.startswith(prefix):
                prefix = prefix[:-1]
                if not prefix:
                    return ""
        return prefix