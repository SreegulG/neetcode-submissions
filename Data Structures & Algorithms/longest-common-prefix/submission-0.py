class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if len(strs)==1:
            return strs[0]
        req_str = ""
        strs = sorted(strs, key=len)
        for i in range(len(strs[0]),-1,-1):
            print([True for word in strs if strs[0][:i] in word])
            if len([True for word in strs if strs[0][:i] in word])==len(strs):
                return strs[0][:i]
        return ""


            

