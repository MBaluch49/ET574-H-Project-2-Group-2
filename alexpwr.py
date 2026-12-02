#Alexander Efstatheou
#Function Name: number_power_n
#Purpose: Calculates numbers being exponentially increased

def number_power_n(base, exponent):
    """
    This function takes a base number and an exponent, and returns the result of raising the base to the power of the exponent."""
    return pow(base, exponent)

if __name__ == "__main__":
    base = float(input("Please enter the base number: "))
    exponent = float(input("Please enter the exponent: "))
    result = number_power_n(base, exponent)
    print(f"{base} raised to the power of {exponent} is {result}.")