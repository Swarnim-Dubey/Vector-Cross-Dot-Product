# CARE PROJECT 1 -

# DOT AND CROSS PRODUCT OF VECTORS

# First time input for vectors

vectors = []
n = int(input("\nHow many vectors do you want to store? \n"))
for i in range(n):
    print(f"\nEnter vector {i + 1}:")
    x = int(input("Enter i: "))
    y = int(input("Enter j: "))
    z = int(input("Enter k: "))
    vectors.append([x, y, z])

while True:
    # Displaying stored vectors -
    print("\nStored Vectors:")
    for index, vec in enumerate(vectors):
        print(f"Vector {index + 1}: ({vec[0]})i + ({vec[1]})j + ({vec[2]})k")

    # Choose vectors
    try:
        v1_index = int(input("\nSelect the first vector number: ")) - 1
        v2_index = int(input("Select the second vector number: ")) - 1

        if v1_index < 0 or v1_index >= len(vectors) or v2_index < 0 or v2_index >= len(vectors):
            print("Invalid vector choice! Try again.")
            continue
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue

    v1 = vectors[v1_index]
    v2 = vectors[v2_index]

    # Choose operation for vectors
    print("\nChoose operation:")
    print("1. Dot Product\n2. Cross Product")
    choice = input("Enter choice (1 or 2): ")

    if choice == "1":
        dot = v1[0]*v2[0] + v1[1]*v2[1] + v1[2]*v2[2]
        print(f"\nDot Product = {dot}")
    elif choice == "2":
        cross = [
            v1[1]*v2[2] - v1[2]*v2[1],
            v1[2]*v2[0] - v1[0]*v2[2],
            v1[0]*v2[1] - v1[1]*v2[0]
        ]
        print(f"\nCross Product = ({cross[0]})i + ({cross[1]})j + ({cross[2]})k")
    else:
        print("Invalid choice!")

    # Next action to be performed
    
    print("\nWhat do you want to do next?")
    print("1. Perform more operations on existing vectors")
    print("2. Add more vectors")
    print("3. Exit")
    action = input("Enter your choice (1 / 2 / 3): ")

    if action == "1":
        continue
    elif action == "2":
        extra = int(input("\nHow many more vectors do you want to add? "))
        for i in range(extra):
            print(f"\nEnter vector {len(vectors) + 1}:")
            x = int(input("Enter i: "))
            y = int(input("Enter j: "))
            z = int(input("Enter k: "))
            vectors.append([x, y, z])
    elif action == "3":
        print("\nGoodbye!")
        break
    else:
        print("Invalid choice!")
