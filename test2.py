"""
The function triangle_validator validates whether the the three sides A,B,C form a valid triangle
A valid triangle satisfies the conditions of the triangle inequality theorem;
the sum of two sides must be greater than the third and all the values must be positive

return
this is a boolean statement:
true if the triangle forms a valid triangle or else false

parameters
int: the length of the sides of the triangle
"""


def triangle_validator(A, B, C):
	
	if A <= 0 or B <=0 or C <= 0:
		return False


	if (A + B) > C and (A + C) > B and (B + C) > A:
		return True

	else:
		return False

"""
The main function allows users to enter the lengths of the triangle
and then it validates whether it forms a triangle or not.

"""
def main():

	value1 = int(input("Enter your first number")) # Enter the first random number
	value2 = int(input("Enter your second number")) # Enter the second random number
	value3 = int(input("Enter your second number")) # Enter the third random number

	print(triangle_validator(value1,value2,value3))


if __name__ == '__main__': # runs the code only when it is called, does'nt run automatically.
	main()
	
	

