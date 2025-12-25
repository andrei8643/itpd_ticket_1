def read_input():
    n = int(input("Введіть кількість тарілок: "))
    plates = []

    for i in range(n):
        plates.append(int(input()))    

    return plates


def min_minutes(plates):
    positive = []

    for x in plates:
        if x > 0:
            positive.append(x)

    unique = set(positive)
    return len(unique)


def main():
    plates = read_input()
    result = min_minutes(plates)
    print("Мінімальна кількість хвилин:", result)


main()
