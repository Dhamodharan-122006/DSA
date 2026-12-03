class Solution:
    def squareIsWhite(self, s: str) -> bool:
        if s[0] in ['a','c','e','g']:
            if int(s[1]) % 2 == 0:
                return True
            else:
                return False
        else:
            if int(s[1]) % 2 == 1:
                return True
            else:
                return False
        