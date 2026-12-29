from shunting_yard import transform
from RPN import interpret

exp = input("ENTER: ")

postfix = transform(exp)

result = interpret(postfix)

print(result)