
'''
Please provide the description of the function
function name : sin
Purpose : take an angle in radian and calculates it trignometric sine value
Parameter : The Parameter would be angle in radian

'''
PI = 3.141592653589793

def custom_sin(x):
    if not isinstance(x, (int, float)) or isinstance(x,bool):
        raise TypeError("Input must be int or float")

    if x == float('inf') or x == float('-inf'):
        raise ValueError (" Infinity is not supported")
    # Reduce x to the range [-2*PI, 2*PI]
 
    x = x % (2 * PI)
    total = 0.0
    term = x # First term in the series (x^1/ 1!)

    # sum the first 15 term with high precision
    for n in range(1,16):
        total += term
        # calculate next term from the previous one : -term * x^2 / ((2n)*(2n+1))
        term = -term * x * x /(( 2 * n) * ( 2 * n +1))

    return total

def custom_factorial(n):
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("factorial() only accepts integral values")
    if n < 0:
        raise ValueError("factorial() not defined for negative values")

    result = 1
    for i in range(1, n + 1):
        result *= i
    return result
