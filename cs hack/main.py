# Console version. Run: python main.py
from actions import ACTIONS
import part_d

print(part_d.load())
while True:
    print("\n=== SafeRoute ===")
    for number, (name, function, inputs) in enumerate(ACTIONS, 1):
        print(f"{number}. {name}")
    choice = input("Choose (0 to exit): ")
    if choice == "0":
        break
    try:
        number = int(choice)
        if number < 1:
            raise IndexError
        name, function, inputs = ACTIONS[number - 1]
    except (ValueError, IndexError):
        print("Invalid choice.")
        continue
    values = [input(f"{label}: ").strip() for label in inputs]
    print(function(*values))
    part_d.save()       # auto-save
