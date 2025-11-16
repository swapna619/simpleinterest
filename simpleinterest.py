# simple_interest.py
# Program to calculate Simple Interest
import sys

def calculate_simple_interest(principal, rate, time):
    """Function to calculate simple interest"""
    return (principal * rate * time) / 100


if __name__ == "__main__":
    print("\n---- Simple Interest Calculator ----\n")
    try:
        # Case 1: Arguments passed (for Jenkins or CLI)
        if len(sys.argv) == 4:
            p = float(sys.argv[1])
            r = float(sys.argv[2])
            t = float(sys.argv[3])
        
        # Case 2: No arguments passed (for console use)
        else:
            p = float(input("Enter the principal amount: "))
            r = float(input("Enter the rate of interest (%): "))
            t = float(input("Enter the time (in years): "))

        interest = calculate_simple_interest(p, r, t)
        print(f"\nPrincipal Amount: {p}")
        print(f"Rate of Interest: {r}%")
        print(f"Time (in years): {t}")
        print(f"Simple Interest = {interest:.2f}\n")

    except ValueError:
        print("Invalid input! Please enter numeric values.")
