def main():
    students = {}

    while True:
        name = input("Введіть ім'я студента (або 'stop' для завершення): ").strip()
        if name.lower() == "stop":
            break

        try:
            grade = int(input(f"Введіть оцінку для {name}: "))
            if grade < 1 or grade > 12:
                print("Оцінка має бути від 1 до 12! Спробуйте ще раз.")
                continue
            students[name] = grade
        except ValueError:
            print("Помилка: потрібно ввести число від 1 до 12.")
            continue

    print("\n--- Результати ---")
    for name, grade in students.items():
        print(f"{name}: {grade}")

    if students:
        avg = sum(students.values()) / len(students)
        print(f"\nСередній бал по групі: {avg:.2f}")

        excellent = [name for name, grade in students.items() if 10 <= grade <= 12]
        good = [name for name, grade in students.items() if 7 <= grade <= 9]
        bad = [name for name, grade in students.items() if 4 <= grade <= 6]
        failed = [name for name, grade in students.items() if 1 <= grade <= 3]

        print(f"Відмінники (10-12): {len(excellent)} -> {', '.join(excellent) if excellent else 'немає'}")
        print(f"Хорошисти (7-9): {len(good)}")
        print(f"Відстаючі (4-6): {len(bad)}")
        print(f"Не здали (1-3): {len(failed)}")
    else:
        print("Список студентів порожній.")

if __name__ == "__main__":
    main()