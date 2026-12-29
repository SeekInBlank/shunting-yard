#Making the infix-to-postfix converter
oustack = []
opstack = []
precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
def transform(expression):
    tokens = expression.split()
    for token in expression.split():
        if token in ['+', '-', '*', '/', '^']:
            if opstack:
                if precedence[token] >> precedence[opstack[-1]]:
                    opstack.append(token)
                else:
                    oustack.append(opstack.pop())
                    opstack.append(token)
            elif not opstack:
                opstack.append(token)
        elif token == tokens[-1]:
                oustack.append(token)
                while opstack:
                    oustack.append(opstack.pop())
        else:
            oustack.append(token)
        print(oustack, ", ", opstack)
    return " ".join(oustack)
if __name__ == "__main__":
    infix = input("Enter infix notation: ")
    transformed_output = print(transform(infix))