class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        window = {}
        count = {}
        for char in t:
            count[char] = count.get(char, 0) + 1
        have = 0
        need = len(count)
        resl = 0
        resr = 0
        reslength = float("infinity")
        l = 0
        for r in range(len(s)):
            char = s[r]
            window[char] = window.get(char, 0) + 1
            if char in count and window[char] == count[char]:
                have += 1
            while have == need:
                if (r - l + 1) < reslength:
                    resl = l
                    resr = r
                    reslength = r - l + 1
                window[s[l]] -= 1
                if s[l] in count and window[s[l]] < count[s[l]]:
                    have -= 1
                l += 1
        return s[resl : resr + 1] if reslength != float("infinity") else ""
