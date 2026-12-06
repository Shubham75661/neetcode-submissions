class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ana = {}

        for x in strs:
            temp = list(x)
            temp = sorted(temp)
            temp2 = "".join(temp)
            if temp2 not in ana:
                ana[temp2] = []
            ana[temp2].append(x)
        
        arr = []
        for v in ana.values():
            arr.append(v)
        return arr