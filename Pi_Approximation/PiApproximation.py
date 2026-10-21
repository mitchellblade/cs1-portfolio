#PiApproximation.py



"""This program takes in a tolerance from a user and approximates pi in the
positive or negative direction of the tolerance with the least number of terms."""


print("We are finding the minimum number of terms needed to get an approximation of pi accurate within our error tolerance.\n")

error = float(input("Input error tolerance:"))

print()

print("Number of terms \t \t Approximaiton\n")


pi = 3.14159265358979

terms = 1

approx = 0

error1 = abs(pi - approx)

while error1 >= error:
    pinum = 4 * ((-1)**(terms + 1)) / ((2 * terms)-1)
    approx += pinum
    print(terms,"\t \t \t \t \t \t", approx)
    terms += 1
    error1 = abs(pi - approx)
