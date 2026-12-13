class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        substitute = {}
        
        for first, second in mappings:
            if first not in substitute:
                substitute[first] = set()
            substitute[first].add(second)

        # print(substitute)
        def can_match(sub_string):
            for i in range(len(sub)):
                ch = sub[i]
                target = sub_string[i]
                if ch == target:
                    continue
                if ch not in substitute or target not in substitute[ch]:
                    return False
            return True
        
        for i in range(len(s) - len(sub) + 1):
            sub_string = s[i:i+len(sub)]
            if can_match(sub_string):
                return True
        
        return False