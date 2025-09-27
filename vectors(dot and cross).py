# PROJECT 1

# DOT AND CROSS PRODUCT OF VECTORS

#taking input for matrix (different vectors (i.e. 3 vectors))
matrix = []
for i in range(3):
    print(f"\nEnter vector {i + 1}:")
    x = int(input("Enter i: "))
    y = int(input("Enter j: "))
    z = int(input("Enter k: "))
    matrix.append([x, y, z])

print("\n\nStored Vectors (3x3 Matrix):")
for index, vec in enumerate(matrix):
    print(f"Vector {index + 1}: {vec}")

# chosing 
v1_index = int(input("Select the first vector (1-3): ")) - 1
v2_index = int(input("Select the second vector (1-3): ")) - 1

vect1 = matrix[v1_index]
vect2 = matrix[v2_index]

print("\nChoose from the following options to do operations on the selected vectors : ")
print("1. Dot Product\n2. Cross Product")
choice = int(input("Enter your choice (1 or 2) : "))

# Dot Prod
if choice == 1:
    dot = vect1[0]*vect2[0] + vect1[1]*vect2[1] + vect1[2]*vect2[2]
    print("The Dot Product of the selected vectors is : ")
    print(dot)

# Cross Prod
elif choice == 2:
    cross = [
        vect1[1]*vect2[2] - vect1[2]*vect2[1],
        vect1[2]*vect2[0] - vect1[0]*vect2[2],
        vect1[0]*vect2[1] - vect1[1]*vect2[0]
    ]
    print("The Cross Product of the selected vectors is : ")
    print(f"({cross[0]})i + ({cross[1]})j + ({cross[2]})k")
else:
    print("Invalid choice. Please enter 1 or 2.")