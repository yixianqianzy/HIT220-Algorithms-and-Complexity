
def hcf(a, b):
    ''' Calculate the Highest Common Factor of both numbers '''
    print(f'Highest Common Factor of {a} and {b}...')
    x = a
    y = b
    counter = 0
    while x != y:
        counter += 1
        if x > y:
            x = x - y
            print(f'\tAdjust X   to: {x:6}')
        elif x < y:
            y = y - x
            print(f'\tAdjust   Y to: {y:6}')
    print(f'Highest Common Factor is: {x:6}')
    print(f'Iterations used: {counter}\n\n')

hcf(97, 83)
hcf(10, 25)
hcf(14, 147)
hcf(34565, 2000)


def gcd(a, b):
	while(b != 0):
		Remainder = a % b
		a = b
		b = Remainder
	return a


g = gcd(54, 8)
print (g)

#Python program to demonstrate working of extended
# Euclidean Algorithm

# function for extended Euclidean Algorithm


def gcdExtended(a, b):
    # Base Case
    if a == 0:
        return b, 0, 1

    gcd, x1, y1 = gcdExtended(b % a, a)

    # Update x and y using results of recursive
    # call
    x = y1 - (b//a) * x1
    y = x1
    return gcd, x, y


# Driver code
a, b = 35, 15
g, x, y = gcdExtended(a, b)
print("gcd(", a, ",", b, ") = ", g)
print('Equation: '+ str(x)+ ' * '+str(a)+ ' + '+ str(y)+ ' * '+str(b)+ ' = '+ str(g))
