def main():
    print("")
    x = int(input("What's x?: "))
    y = int(input("What's y?: "))
    
    result = (f"\n{identification(x, y)}\n{equivalence(x, y)}\n")
    print(result)

def identification(x, y):
    if x < y:
        return(f"x = {x} is less than y = {y}")
    elif x > y:
        return(f"x = {x} is greater than y = {y}")
    else:
        return(f"x = {x} is equal to y = {y}")

def equivalence(x, y):
    if x < y or x > y:
        return("x is not equal to y")
    else:
        return("x is equal to y")

main()

'''
x = int(input("What's x?: "))
y = int(input("What's y?: "))

if x < y:
    print(f"x = {x} is less than y = {y}")
elif x > y:
    print(f"x = {x} is greater than y = {y}")
else:
    print(f"x = {x} is equal to y = {y}")
'''