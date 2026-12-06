class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        valSet = set()

        for x in strs:
            val = 0
            for y in list(x):
                val += ord(y)
            valSet.add(val)

        ana = {}
        for x in valSet:
            ana[x] = []

        for x in strs:
            val = 0
            for y in list(x):
                val += ord(y)
            ana[val].append(x)
        
        ans = []
        for k, v in ana.items():
            ans.append(v)

        return ans