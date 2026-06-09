def Add(numbers):
    if numbers == "":
        return 0

    # zamiana \n na przecinek
    numbers = numbers.replace("\n", ",")

    parts = numbers.split(",")

    # walidacja - nie moze byc pustego elementu
    for p in parts:
        if p.strip() == "":
            raise ValueError("zle dane")

    return sum(int(p) for p in parts)
