#Making the infix-to-postfix converter
oustack = []
opstack = []
queue = []
precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
def transform(expression):
    tokens = expression.split()
    for token in expression.split():
        if token in ['+', '-', '*', '/', '^']:
            opstack.append(token)
        elif token == tokens[-1]:
            oustack.append(token)
            while opstack:
                oustack.append(opstack.pop())
        else:
            oustack.append(token)
        print(oustack, ", ", opstack)
    return " ".join(oustack)
infix = input("Enter infix notation: ")
print(transform(infix))