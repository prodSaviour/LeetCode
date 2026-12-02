class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        maglen = len(magazine)
        if ransomNote in magazine:
            return True
        else:
            for i in ransomNote:
                magazine = magazine.replace(i, "", 1)
            if (maglen - len(magazine)) == len(ransomNote):
                return True
            else:
                return False