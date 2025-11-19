#This closure function will return a Fibonacci number for a given number 
def caching_fibonacci():
    cache={}                      #creating empty dict
    def fibonacci(n):
        if n<0:                   # if number is zero, return zero
            return 0
        elif n==1:                # if number is 1, return 1
            return 1
        elif n in cache:          # if number already exists in dict, return it
            return cache[n]
        else:
            cache[n]=fibonacci(n-1)+fibonacci(n-2) # if it's a new number, call same function to calc a Fibonacci number and add to the dict
            return cache[n]
    return fibonacci               # return an inner function

fib=caching_fibonacci()
# calculate fibonacci number for given numbers, ie 10 and 15
print(fib(10))
print(fib(15))