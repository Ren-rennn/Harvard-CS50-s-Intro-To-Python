def main():
    x = int(input("What's x?: "))
    print("x squared is", square(x))

def square(n):
    #3 ways to do exponent
    '''
    return n*n
    '''

    '''
    return n ** 2
    '''

    return pow(n,2)

main()


'''
#FUNCTIONLESS
#Support float input
x = float(input("What's x?: "))
y = float(input("What's y?: "))

#normal addition
z = x + y

#round to nearest integer
z = round(x + y)

#normal print
print(z)

#different format

print(f"{z:,}")
'''