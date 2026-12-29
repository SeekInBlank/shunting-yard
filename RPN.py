def interpret(expression):
    stack = []
    for token in expression.split():
        if token.isdigit():
            stack.append(int(token))
        else:
            b = stack.pop()
            if len(stack) == 0:
                a = 0
            else:
                a = stack.pop()
            if token == '+':
                stack.append(a + b)
            elif token == '-':
                stack.append(a - b)
            elif token == '*':
                stack.append(a * b)
            elif token == '/':
                stack.append(a / b)
            elif token == '^':
                stack.append(pow(a,b))
        print(stack)
    if stack:
        return stack.pop()
    elif not stack:
        print("No input")
if __name__ == "__main__":
    postfix_expression = input("Enter postfix: ")
    print("Result: ", interpret(postfix_expression))