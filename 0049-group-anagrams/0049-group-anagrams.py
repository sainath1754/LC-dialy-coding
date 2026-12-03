class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        res = {}
        for i in strs:
            key=str(sorted(i))
            if key in res.keys():
                res[key].append(i)
            else:
                res[key]=[i]
        return list(res.values())