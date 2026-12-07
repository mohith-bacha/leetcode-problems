class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        t = ""
        strs = sorted(strs)
        st = strs[0]
        en = strs[-1]
        for i in range(min(len(st), len(en))):
            if st[i] != en[i]:
                return t
            t += st[i]
        return t