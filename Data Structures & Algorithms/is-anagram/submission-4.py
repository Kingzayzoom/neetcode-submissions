class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        if set(s) != set(t):
            return False
        hashtable2 = {}
        hashtable = {}

        for char in s:
            if char in hashtable:
                hashtable[char] += 1
            else:
                hashtable[char] = 1

        for cha in t:
            if cha in hashtable2:
                hashtable2[cha] += 1
            else:
                hashtable2[cha] = 1
        return hashtable == hashtable2
