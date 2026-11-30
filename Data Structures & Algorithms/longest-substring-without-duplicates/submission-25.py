class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0;
        r = 0;
        hashmap = defaultdict(int)
        result = 0
        while r < len(s):
            if s[r] in hashmap:
                l = max(hashmap[s[r]] + 1, l)
            result = max(result, r - l + 1)
            hashmap[s[r]] = r
            r += 1
        return result