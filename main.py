import pandas as pd
from function import verify_user, calculate_tax, save_to_csv, read_from_csv

FILENAME = "tax_records.csv"

def main():
    print("Malaysian Tax Calculator")
    
    while True:
        ic = input("Enter IC (12 digits): ").strip()
        if len(ic) == 12 and ic.isdigit():
            break
        print("Invalid IC")

    df = read_from_csv()
    is_registered = df is not None and 'IC' in df.columns and ic in df['IC'].astype(str).values

    if is_registered:
        while True:
            pwd = input("Password (last 4 digits): ")
            if verify_user(ic, pwd):
                print("Login OK")
                break
            print("Wrong")
    else:
        print("Registering new user...")
        temp = {"IC": ic, "Income": 0, "Tax_Relief": 0, "Tax_Payable": 0}
        save_to_csv(temp)
        while True:
            pwd = input("Set password (last 4 digits): ")
            if verify_user(ic, pwd):
                print("Registered")
                break
            print("Mismatch")

    while True:
        try:
            income = float(input("Annual income (RM): "))
            if income >= 0: break
        except: print("Invalid")
    while True:
        try:
            relief = float(input("Total relief (RM): "))
            if relief >= 0: break
        except: print("Invalid")

    tax = calculate_tax(income, relief)
    print(f"Tax payable: RM {tax:.2f}")

    record = {"IC": ic, "Income": income, "Tax_Relief": relief, "Tax_Payable": tax}
    save_to_csv(record)

    print("\nAll records:")
    print(read_from_csv().to_string(index=False))

if __name__ == "__main__":
    main()