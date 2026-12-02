class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        for ch in s:
            if ch in t:
                t = t.replace(ch,"",1)
            else:
                return ch
        return t