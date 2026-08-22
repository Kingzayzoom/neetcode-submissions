class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dictt = {}
        for char in s:
            if char in dictt:
                dictt[char] += 1
            else:
                dictt[char] = 0
        dict2 = {}
        for car in t:
            if car in dict2:
                dict2[car] += 1
            else:
                dict2[car] = 0
        return dictt == dict2
        



        