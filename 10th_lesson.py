def add(n1,n2):
    return n1+n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2
def substract(n1,n2):
    return n1-n2

def calculator():
    dictionary={
        "+":add,
        "-":substract,
        "*":multiply,
        "/":divide
    }

    n1= float(input("whats your first number?: "))
    operation= input(""" 
    +
    -
    /
    *
    pick an operation: 
    """)
    n2= float(input("whats the next number?: "))

    result=dictionary[operation](n1,n2)
    print(f"your result is : {result} ")
    y_or_n = input(f"type 'y' if you want to continue with {result} or type 'n' to start a new calculation ")

    while y_or_n ==  "y" :
        operation= input(""" 
        +
        -
        /
        *
        pick an operation: 
        """)
        n4= float(input("whats the next number?: "))
        result=dictionary[operation](result,n4)
        print(f"your result is : {result} ")
        y_or_n = input(f"type 'y' if you want to continue with {result} or type 'n' to start a new calculation ")
    else:
        calculator()
calculator()