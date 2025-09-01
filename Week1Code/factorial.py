import time


def factorialUnderIteration(n):
    start_time = time.time()
    ret = 1;

    for i in range(2, n + 1):

        ret *= i;
    print("--- %s seconds ---" % (time.time() - start_time))
    return ret;



# recursive method to find factorial of given number

def factorialUnderRecursion(n):

    if (n == 0):

        
        print("--- %s seconds ---" % (time.time() - start_time))
        return 1;
     # recursion 

    return n * factorialUnderRecursion(n - 1);



num = 10;
start_time = time.time()
print("Factorial of",num,"using Recursion is:",

                    factorialUnderRecursion(num));

 

print("Factorial of",num,"using Iteration is:",

                    factorialUnderIteration(num));
