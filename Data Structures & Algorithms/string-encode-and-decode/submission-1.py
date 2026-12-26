from typing import List
import pdb

class Solution:

    def encode(self, strs: List[str]) -> str:
        res=""
        for element in strs:
            len_char = len(element)
            encoded = str(len_char)+'#'+element
            res=res+encoded
        return res
            
    def decode(self, s: str) -> List[str]:
        res = []
        i = 0
        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1

            count = int(s[i:j])
            start = j + 1

            res.append(s[start:start + count])

            i = start + count
        return res 

# if __name__ == "__main__":
#     cases = [
#         ["neet", "code", "love", "you"],
#         ["we", "say", ":", "yes"],
#         [""],
#         [],
#         ["hello"],
#         ["a#b", "12"],
#         ["abcdefghijkl", "x"],
#     ]

#     for strs in cases:
#         sol = Solution()
#         print("INPUT  :", strs)
#         try:
#             encoded = sol.encode(strs)
#             print("ENCODED:", repr(encoded))
#             decoded = sol.decode(encoded)
#             print("DECODED:", decoded)
#             print("RESULT :", "PASS" if decoded == strs else "FAIL")
#         except Exception as e:
#             print("ERROR  :", type(e).__name__, e)
#         print("-" * 40)