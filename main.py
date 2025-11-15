from tkinter import *

def calculate_interest():
    try:
        principal = float(principal_entry.get())
        rate = float(rate_entry.get())
        time = float(time_entry.get())
        period = int(period_entry.get()) # Compounding periods per year

        # Simple Interest
        simple_interest = (principal * rate * time) / 100
        simple_interest_result.set(f"{simple_interest:.2f}")

        # Compound Interest
        # A = P * (1 + R/n)^(n*t) - P
        compound_interest = principal * ((1 + (rate / (100 * period))) ** (period * time)) - principal
        compound_interest_result.set(f"{compound_interest:.2f}")

    except ValueError:
        simple_interest_result.set("Invalid Input")
        compound_interest_result.set("Invalid Input")

root = Tk()
root.title("Interest Calculator")

Label(root, text="Principal Amount:").grid(row=0, column=0, padx=5, pady=5)
principal_entry = Entry(root)
principal_entry.grid(row=0, column=1, padx=5, pady=5)

Label(root, text="Rate of Interest (%):").grid(row=1, column=0, padx=5, pady=5)
rate_entry = Entry(root)
rate_entry.grid(row=1, column=1, padx=5, pady=5)

Label(root, text="Time (Years):").grid(row=2, column=0, padx=5, pady=5)
time_entry = Entry(root)
time_entry.grid(row=2, column=1, padx=5, pady=5)

Label(root, text="Compounding Periods per Year:").grid(row=3, column=0, padx=5, pady=5)
period_entry = Entry(root)
period_entry.grid(row=3, column=1, padx=5, pady=5)