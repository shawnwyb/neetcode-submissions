class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        result = 0
        seen = {}
        l = 0
        r = 0
        maxf = 0
        while r < len(s):
            seen[s[r]] = seen.get(s[r], 0) + 1
            maxf = max(maxf, seen[s[r]])
            while (r - l + 1) - maxf > k:
                seen[s[l]] -= 1
                l += 1
            result = max(result, r - l + 1)
            r += 1
        return result