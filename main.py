import os

LINE = "You slapped me into the laundry basket at 6:30 yesterday, so today I'm on strike until management apologizes and stops treating snooze like a contact sport."

def main():
    for path in ("/output/entry.txt", "./entry.txt"):
        try:
            os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
            with open(path, "w", encoding="utf-8") as f:
                f.write(LINE)
            break
        except OSError:
            continue
    print(LINE)

if __name__ == "__main__":
    main()
