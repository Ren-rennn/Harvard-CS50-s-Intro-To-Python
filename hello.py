def main():
    name = input("Whats your name: ").strip().title()
    hello(name)

def hello(to="World"):
    print("Hello,",to)

main()

'''
#FUNCTION V1
#world is defined default value by the coder, can change to literally anything
def hello(to="World"):
    print("Hello,",to)

hello()
name = input("Whats your name: ").strip().title()
hello(name)
'''

'''
#FUNCTION-LESS
# Ask user name #Even Better shortcut!!!
name = input("Whats your name?: ").strip().title()


1.)
#Remove whitespace from str
name = name.strip()

#Capitalize user name
name = name.capitalize()

#Much better capitalization
name = name.title()

2.)
#Better shortcut
name = name.strip().title()


# Say Hello and Display user name
print(f"Hello, {name}")
'''