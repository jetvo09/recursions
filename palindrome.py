text = input("").lower()
def is_palindrome(text):
    if len(text) <= 1:
        return True
    if s[0] != 0[-1]:
        return False
    return is_palindrome(s[1:-1])
print(is_palindrome(text))
