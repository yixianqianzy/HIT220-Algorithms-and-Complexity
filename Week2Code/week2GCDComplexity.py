#The Euclidean Algorithm for finding GCD(A,B) is as follows (if A<B): If A = 0 then GCD(A,B)=B, since the GCD(0,B)=B, and we can stop.
#If we write A in quotient remainder form (A = B.Q + R) then GCD( A, B) = GCD (A, R)
#run
# pip3 install memory_profiler, guppy3
import timeit
import gc
import math  # memory_profiler
import sys
import getopt


def hcf(a, b):
    #Compacted routine for GCD. Show that this is the same as slide 1 of the exercise slides:
    ''' Calculate the Highest Common Factor of both numbers '''

    #print(f'Highest Common Factor of {a} and {b}...')
    x = a
    y = b
    global counter, gcdy
    counter = 0
    gcdy = 0
    while x != y:
        counter += 1
        if x > y:
            x = x - y
           # print(f'\tAdjust X   to: {x:6}')
        elif x < y:
            y = y - x
            #print(f'\tAdjust   Y to: {y:6}')
    gcdy = max(x, y)
    #print(f'Highest Common Factor is: {x:6}')
    #print(f'Iterations used: {counter}\n\n')


def gcd(a, b):
    ''' Calculate the Highest Common Factor of both numbers '''

    #print(f'Highest Common Factor of {a} and {b}...')
    x = a
    y = b
    global counter, gcdy
    counter = 0
    gcdy = 0
    while x > 0 and y > 0:

        counter += 1
        if x > y:
            div = math.floor(x/y)
            #change x to remainder
            x = x-div*y
            #print(f'\tAdjust X   to: {x:6}')
        elif x < y:
            div = math.floor(y/x)
            y = y-div*x
            #print(f'\tAdjust   Y to: {y:6}')
    gcdy = max(x, y)


def gcdAngie(a, b):

    counter = 0
    while a % b > 0:
        counter += 1
        a, b = b, a % b

    gcdy = max(a, b)


if __name__ == '__main__':
    #    try:
    #      opts, args = getopt.getopt(sys.argv[1:],"hi:o:")
    #    except getopt.GetoptError:
    #        sys.exit(2)
    #    print (opts, args)
    #if args[0]=="space":

    #Space complexity profile
    # @profile
    #hcfProfile(97001,830)
    #else:

    # h = hpy()

    duration = timeit.timeit('hcf(97001,830),gc.enable()',
                             setup="from __main__ import hcf", number=10000)
    print(f'GCD : {gcdy}')
    print(f'Duration per 10000 for HCF: {duration*100}')
    print(f'Iterations used: {counter}')
    print(f'Duration per iteration: {duration/counter}\n')

    print(f'GCD : {gcdy}')
    duration = timeit.timeit(
        'gcd(97001,830),gc.enable()', setup="from __main__ import gcd", number=10000)
    print(f'Duration per 10000 for  GCD: {duration*100}')
    print(f'Iterations used: {counter}')
    print(f'Duration per iteration: {duration/counter}\n')
    #start heap here
    #h.setrelheap()

    print(f'GCD : {gcdy}')
    duration = timeit.timeit('gcdAngie(97001,830),gc.enable()',
                             setup="from __main__ import gcdAngie", number=10000)
    print(f'Duration per 10000s for  GCDAngie: {duration*100}')
    print(f'Iterations used: {counter}')
    print(f'Duration per iteration: {duration/counter}')

    print()

gcd(97, 83)
hcf(100, 250)
hcf(1400, 14700)
hcf(34565, 20000)
