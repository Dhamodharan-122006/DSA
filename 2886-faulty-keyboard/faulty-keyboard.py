class Solution:
    def finalString(self, s: str) -> str:
        res = ""
        for i in range(len(s)):
            if s[i] != "i":
                res += s[i]
            else:
                rev = res[::-1]
                res = rev
        return res
        