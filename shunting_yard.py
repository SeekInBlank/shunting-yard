#Making the infix-to-postfix converter
oustack = []
opstack = []
queue = []
precedence = {'+': 1, '-': 1, '*': 2, '/': 2, '^': 3}
def transform(expression):
    tokens = expression.split()
    for token in expression.split():
        if token in ['+', '-', '*', '/', '^']:
            if opstack:
                if precedence[token] >> precedence[opstack[-1]]:
                    opstack.append(token)
                else:
                    queue.append(token)
            elif not opstack:
                opstack.append(token)
        elif token == tokens[-1]:
            if not queue:
                oustack.append(token)
            else:
                queue.append(token)
            
            while opstack:
                oustack.append(opstack.pop())
            while not opstack and queue:
                oustack.append(queue.pop())
        else:
            if not queue:
                oustack.append(token)
            else:
                queue.append(token)
        print(oustack, ", ", opstack, ", ", queue)
    return " ".join(oustack)
infix = input("Enter infix notation: ")
print(transform(infix))