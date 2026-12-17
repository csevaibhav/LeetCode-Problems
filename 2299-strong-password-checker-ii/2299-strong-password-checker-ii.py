class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password)<8:
            return False

        lower = False
        upper = False
        digit = False
        special = False

        for i, char in enumerate(password):
            if i > 0 and char == password[i - 1]:
                return False
            
            if char.islower():
                lower = True
            elif char.isupper():
                upper = True
            elif char.isdigit():
                digit = True
            elif char in "!@#$%^&*()-+":
                special = True

        return lower and upper and digit and special
        