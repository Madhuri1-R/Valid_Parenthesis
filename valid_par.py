def is_valid(s):
    stack = []
    for ch in s:
        if ch in "({[":
            stack.append(ch)
        else:
            if not stack:
                return False
            top = stack.pop()
            if (ch == ')' and top != '(') or \
               (ch == '}' and top != '{') or \
               (ch == ']' and top != '['):
                return False
    return len(stack) == 0
s = input("Enter parentheses string: ")
if is_valid(s):
    print("Valid Parentheses")
else:
    print("Invalid Parentheses")