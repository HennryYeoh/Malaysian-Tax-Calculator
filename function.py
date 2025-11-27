import pandas as pd

def verify_user(ic_number: str, password: str) -> bool:
    """Verify if IC is 12 digits and password matches last 4 digits."""
    if len(ic_number) != 12 or not ic_number.isdigit():
        return False
    return password == ic_number[-4:]

def calculate_tax(income: float, tax_relief: float) -> float:
    """Calculate tax payable based on Malaysian 2025 resident rates."""
    chargeable = max(0, income - tax_relief)
    if chargeable <= 5000:
        return 0
    tax = 0
    brackets = [
        (20000, 0.01), (35000, 0.03), (50000, 0.06), (70000, 0.11),
        (100000, 0.19), (250000, 0.24), (400000, 0.25), (600000, 0.26),
        (1000000, 0.28), (2000000, 0.29), (float('inf'), 0.30)
    ]
    prev = 5000
    for upper, rate in brackets:
        if chargeable > upper:
            tax += (upper - prev) * rate
            prev = upper
        else:
            tax += (chargeable - prev) * rate
            break
    return round(tax, 2)

def save_to_csv(data: dict, filename: str = "tax_records.csv") -> None:
    """Append user data to CSV, force IC as string with leading zero."""
    df_new = pd.DataFrame([data]).astype({"IC": str})
    try:
        df = pd.read_csv(filename, dtype={"IC": str})  # ← force string
        df = pd.concat([df, df_new], ignore_index=True)
    except FileNotFoundError:
        df = df_new
    df.to_csv(filename, index=False)

def read_from_csv(filename: str = "tax_records.csv"):
    """Read CSV and keep IC as string with leading zero."""
    try:
        return pd.read_csv(filename, dtype={"IC": str})
    except FileNotFoundError:
        return None

