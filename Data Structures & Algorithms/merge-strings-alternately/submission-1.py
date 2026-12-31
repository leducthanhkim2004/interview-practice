class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        m = len(word1) -1
        n = len(word2) -1
        res = ""
        index_1, index_2 = 0, 0
        while index_1 <= m and index_2 <= n:
            res +=  word1[index_1] + word2[index_2]
            index_1 += 1
            index_2 += 1
        if index_1 <= m:
            res = res + word1[index_1:]
        elif index_2 <= n :
            res = res + word2[index_2:]
        return res 