bill = float(input("Total bill amount: "))
tip_percent = float(input("Tip percentage (e.g. 10, 15, 20): "))
people = int(input("How many people are splitting? "))

tip = bill * (tip_percent / 100)
total = bill + tip
per_person = total / people

print(f"\nTip: {tip:.2f}")
print(f"Total with tip: {total:.2f}")
print(f"Each person pays: {per_person:.2f}")
print("hi hellow..")
print("branch concept..")
print("new branch added.")
print("last branch..")