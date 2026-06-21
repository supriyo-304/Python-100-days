
    
def text_block():
    x= input ("Pick an operation\n+\n-\n*\n/\n")
    return x
def add (n1,n2):
    return n1 + n2
def subtract (n1,n2):
    return n1 - n2
def multiply (n1,n2):
    return n1 *n2
def divide (n1,n2):
    return n1 / n2
    
operations= {
    "+" : add,
    "-" : subtract,
    "*" : multiply,
    "/" : divide,
 }

def calculator():
   print ('''
 ___________________
|  _______________  |
| |  0.           | |
| |_______________| |
|  ___ ___ ___ ___  |
| | C | ± | % | ÷ | |
| |___|___|___|___| |
| | 7 | 8 | 9 | × | |
| |___|___|___|___| |
| | 4 | 5 | 6 | - | |
| |___|___|___|___| |
| | 1 | 2 | 3 | + | |
| |___|___|___|___| |
| |   0   | . | = | |
| |_______|___|___| |
|___________________|
''')
   accumulate = True
   num1 = float(input("Enter the 1st number: "))
   while accumulate:
       oper=text_block()
       num2 = float(input("Enter the 2nd number: "))
       answer = operations[oper](num1,num2)
       print(f"\n{num1} {oper} {num2} = {answer}")
       choice = input(f"Type 'Y' to continue with {answer} or 'N' to start a new calculation\n").upper()
       if choice == "Y":
           num1 = answer
       else:
           accumulate = False
           print ("\n"*50)
           calculator()
 
calculator()
 
 