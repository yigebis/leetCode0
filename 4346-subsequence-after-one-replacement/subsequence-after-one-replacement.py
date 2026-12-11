class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        right_most_index = [-1]*len(s)
        t_ind = len(t) - 1

        for i in range(len(s) - 1, -1, -1):
            while t_ind >= 0 and t[t_ind] != s[i]:
                t_ind -= 1
            if t_ind >= 0:
                right_most_index[i] = t_ind
                t_ind -= 1
            else:
                break

        t_ind = 0
        for i in range(len(s) - 1):
            s_rem = len(s) - i
            t_rem = len(t) - t_ind
            if s_rem > t_rem:
                return False
            if s[i] == t[t_ind]:
                t_ind += 1
                continue
            # choice 1: check for replacement
            if right_most_index[i+1] >= t_ind + 1:
                return True
            else:
                while t_ind < len(t) and s[i] != t[t_ind]:
                    t_ind += 1
                if t_ind < len(t):
                    t_ind += 1
                else:
                    # print(i, t_ind)
                    return False
        
        return t_ind < len(t)