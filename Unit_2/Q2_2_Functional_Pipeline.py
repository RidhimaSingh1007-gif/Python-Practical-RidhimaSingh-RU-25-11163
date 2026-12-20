operations_count = 0


def fibonacci(n):
    global operations_count
    operations_count += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)



def factorial(n):
    global operations_count
    operations_count += 1

    if n <= 1:
        return 1

    return n * factorial(n - 1)



def recursive_sum(numbers, index=0):
    global operations_count
    operations_count += 1

    if index == len(numbers):
        return 0

    return numbers[index] + recursive_sum(numbers, index + 1)



def binary_search(numbers, target, low, high):
    global operations_count
    operations_count += 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if numbers[mid] == target:
        return mid

    elif target < numbers[mid]:
        return binary_search(numbers, target, low, mid - 1)

    else:
        return binary_search(numbers, target, mid + 1, high)



def student_details(name, course="B.Tech CSE"):
    print("Student Name:", name)
    print("Course:", course)



def calculate_bill(price, quantity, discount=0):
    total = price * quantity
    final_amount = total - (total * discount / 100)
    return final_amount



def scope_demo():
    global operations_count

    local_message = "This is a local variable"
    operations_count += 1

    print(local_message)
    print("Global operation counter:", operations_count)



def data_pipeline():

    print("\n===== DATA TRANSFORMATION PIPELINE =====")

    numbers = list(map(
        float,
        input("Enter numbers separated by spaces: ").split()
    ))

    
    cleaned = list(filter(lambda x: x >= 0, numbers))

    
    evens = list(filter(
        lambda x: x % 2 == 0,
        cleaned
    ))

    
    discounted = list(map(
        lambda x: round(x * 0.90, 2),
        cleaned
    ))

    
    squared = list(map(
        lambda x: x ** 2,
        cleaned
    ))

    print("\nOriginal List:", numbers)
    print("After Removing Negatives:", cleaned)
    print("Even Numbers:", evens)
    print("After 10% Discount:", discounted)
    print("Squared Values:", squared)



def main():

    while True:

        print("\n========== FUNCTIONAL DATA TOOLKIT ==========")
        print("1. Fibonacci Sequence")
        print("2. Factorial")
        print("3. Recursive List Sum")
        print("4. Recursive Binary Search")
        print("5. Default and Keyword Arguments")
        print("6. Local and Global Scope")
        print("7. Data Transformation Pipeline")
        print("8. Display Total Operations")
        print("9. Exit")

        choice = input("\nEnter your choice: ")

        try:

            if choice == "1":

                n = int(input("Enter number of terms: "))

                if n < 0 or n > 30:
                    print("Enter a number between 0 and 30.")
                    continue

                print("Fibonacci Sequence:")

                for i in range(n):
                    print(fibonacci(i), end=" ")

                print()

            elif choice == "2":

                n = int(input("Enter a number: "))

                if n < 0 or n > 900:
                    print("Enter a number between 0 and 900.")
                    continue

                print("Factorial:", factorial(n))

            elif choice == "3":

                numbers = list(map(
                    int,
                    input("Enter numbers separated by spaces: ").split()
                ))

                print("Sum:", recursive_sum(numbers))

            elif choice == "4":

                numbers = list(map(
                    int,
                    input("Enter sorted numbers separated by spaces: ").split()
                ))

                if numbers != sorted(numbers):
                    print("Please enter numbers in sorted order.")
                    continue

                target = int(input("Enter target value: "))

                result = binary_search(
                    numbers, target, 0, len(numbers) - 1
                )

                if result == -1:
                    print("Element not found.")

                else:
                    print("Element found at index:", result)

            elif choice == "5":

                print("\nDefault Argument Example:")
                student_details("Ridhima")

                print("\nKeyword Argument Example:")
                amount = calculate_bill(
                    quantity=2,
                    price=500,
                    discount=10
                )

                print("Final Bill Amount:", amount)

            elif choice == "6":

                scope_demo()

            elif choice == "7":

                data_pipeline()

            elif choice == "8":

                print("Total Operations Executed:", operations_count)

            elif choice == "9":

                print("Exiting Functional Data Toolkit.")
                break

            else:

                print("Invalid choice! Please try again.")

        except ValueError:

            print("Invalid input! Please enter valid numeric values.")

        except RecursionError:

            print("Input is too large for recursive processing.")


if __name__ == "__main__":
    main()
