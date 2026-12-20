import math


class NegativeSqrtError(Exception):
    pass



calculation_history = []


def scientific_calculator():

    while True:

        print("\n========== SCIENTIFIC CALCULATOR ==========")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Power")
        print("6. Square Root")
        print("7. Logarithm")
        print("8. Sine")
        print("9. Cosine")
        print("10. Tangent")
        print("11. View Calculation History")
        print("12. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "12":
            print("Calculator closed.")
            break

        if choice == "11":
            print("\n========== CALCULATION HISTORY ==========")

            if not calculation_history:
                print("No valid calculations available.")

            else:
                for index, record in enumerate(
                    calculation_history, start=1
                ):
                    print(f"{index}. {record}")

            continue

        audit_status = "FAILED"

        try:

            
            if choice in ["1", "2", "3", "4", "5"]:

                num1 = float(input("Enter first number: "))
                num2 = float(input("Enter second number: "))

                if choice == "1":
                    result = num1 + num2
                    operation = "Addition"

                elif choice == "2":
                    result = num1 - num2
                    operation = "Subtraction"

                elif choice == "3":
                    result = num1 * num2
                    operation = "Multiplication"

                elif choice == "4":

                    if num2 == 0:
                        raise ZeroDivisionError(
                            "Cannot divide by zero."
                        )

                    result = num1 / num2
                    operation = "Division"

                elif choice == "5":

                    result = math.pow(num1, num2)
                    operation = "Power"

            
            elif choice == "6":

                num = float(input("Enter number: "))

                if num < 0:
                    raise NegativeSqrtError(
                        "Square root of a negative number is not allowed."
                    )

                result = math.sqrt(num)
                operation = "Square Root"

            
            elif choice == "7":

                num = float(input("Enter number: "))

                result = math.log(num)
                operation = "Natural Logarithm"

            
            elif choice in ["8", "9", "10"]:

                angle = float(input("Enter angle in degrees: "))

                radians = math.radians(angle)

                if choice == "8":
                    result = math.sin(radians)
                    operation = "Sine"

                elif choice == "9":
                    result = math.cos(radians)
                    operation = "Cosine"

                elif choice == "10":
                    if math.isclose(
                        math.cos(radians), 0,
                        abs_tol=1e-12
                    ):
                        raise ValueError(
                            "Tangent is undefined at this angle."
                        )

                    result = math.tan(radians)
                    operation = "Tangent"

            else:
                print("Invalid menu choice.")
                continue

            
            if not math.isfinite(result):
                raise OverflowError(
                    "Calculation produced an infinite or invalid result."
                )

        except ValueError as error:

            print("Value Error:", error)

        except ZeroDivisionError as error:

            print("Division Error:", error)

        except OverflowError as error:

            print("Overflow Error:", error)

        except NegativeSqrtError as error:

            print("Custom Exception:", error)

        except Exception as error:

            print("Unexpected Error:", error)

        else:

            
            print("\nOperation:", operation)
            print("Result:", result)

            calculation_history.append(
                f"{operation}: {result}"
            )

            audit_status = "SUCCESS"

        finally:

            
            print("Audit Status:", audit_status)
            print("Calculation attempt completed.")
            print("------------------------------------")


if __name__ == "__main__":

    print("WELCOME TO SCIENTIFIC CALCULATOR")

    scientific_calculator()

    print("\n========== FINAL AUDIT REPORT ==========")
    print("Total Valid Calculations:",
          len(calculation_history))

    print("Calculation History:")

    for record in calculation_history:
        print(record)

    print("\nCalculator Session Ended.")
