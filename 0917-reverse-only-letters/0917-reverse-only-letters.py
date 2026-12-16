class Solution:
    def reverseOnlyLetters(self, s: str) -> str:
        arr = list(s)
        lft, rgt = 0, len(arr)-1
        while lft < rgt:
            if not arr[lft].isalpha():
                lft += 1
            elif not arr[rgt].isalpha():
                rgt -= 1
            else:
                arr[lft], arr[rgt] = arr[rgt], arr[lft]
                lft += 1
                rgt -= 1
        return "".join(arr)
        