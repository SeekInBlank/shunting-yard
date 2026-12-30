#Making the infix-to-postfix converter
precedence = {'(': 0, '+': 1, '-': 1, '*': 2, '/': 2, '^': 3}

def transform(expression):
    oustack = []
    opstack = []
    tokens = expression.split()
    for token in tokens:
        print("TOken: ", token)
        if token in ['+', '-', '*', '/', '^']:
            if opstack:
                if precedence[token] <= precedence[opstack[-1]]:
                    if token == '^' and opstack[-1] == '^':
                        opstack.append(token)
                    else:
                        while opstack and precedence[token] <= precedence[opstack[-1]]:
                            oustack.append(opstack.pop())
                        opstack.append(token)
                else:
                    opstack.append(token)
            elif not opstack:
                opstack.append(token)
        elif token == '(':
            opstack.append(token)
        elif token == ')':
            while opstack[-1] != '(':
                oustack.append(opstack.pop())
            opstack.pop()
        
        else:
            oustack.append(token)
        print(oustack, ", ", opstack)
    
    while opstack:
        oustack.append(opstack.pop())
    return " ".join(oustack)


if __name__ == "__main__":
    infix = input("Enter infix notation: ")
    transformed_output = print(transform(infix))