#TableAndTriangle.py

"""This program will create a triangle of asterisks from a given number of 
rows, and this program will create a rectangle of asterisks from a 
given number of rows and columns."""

num_rows = int(input("Enter a number of rows:"))

num_col = int(input("Enter a number of columns:"))


if 0 <= num_col <= 80:
    print(f"The following rectangle has {num_rows} rows and {num_col} columns:\n")
    for counter1 in range(num_rows):
        for counter2 in range(num_col):
            print("*", end="")
        print()
    print()
    if num_rows > 0:
        print(f"The following triangle has {num_rows} rows:\n")
        num_rows2 = num_rows
        num_rows3 = num_rows
        for counter in range(num_rows2):
            num_rows = num_rows3
            while num_rows != 0:
                print("*", end="")
                num_rows -= 1
            
            num_rows3 -= 1
        
            print()        
    else:
        print("Number of rows must be greater than zero.")
    

else:
    print("Number of columns must be less than or equal to 80")
    
    
