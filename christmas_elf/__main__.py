presents = {}


def get_a_number(msg, first=True):
    if not first:
        msg += " (input must be a number) "
    inpt = input(msg)
    try:
        return int(inpt)
    except ValueError:
        return get_a_number(msg, first=False)


if __name__ == "__main__":
    # Ask the user to add recipients
    while True:
        inpt = input("Enter the name of a recipient or press Enter when done: ")
        if not inpt:
            break
        if inpt in presents:
            print("%s is already in the list." % inpt)
            continue
        presents[inpt] = {"counter": 0}

    # For each recipient, ask how many presents they have
    for recipient in presents:
        while True:
            amount = get_a_number("How many presents does %s have? " % recipient)
            if amount < 0:
                print("Please enter a number that is 0 or more.")
                continue
            presents[recipient]["amount"] = amount
            break

    # Build a queue, interleaving recipients so presents are spread evenly
    total_presents = sum(recipient["amount"] for recipient in presents.values())
    ts = []
    for i, (person, recipient) in enumerate(presents.items()):
        if recipient["amount"] <= 0:
            continue
        step = float(total_presents) / recipient["amount"]
        for j in range(1, recipient["amount"] + 1):
            ts.append((step * j, i, person))
    ts.sort()
    if not ts:
        print("No presents to give!")
    else:
        for score, _, name in ts:
            print(name)
        given = 0
        for score, _, name in ts:
            given += 1
            input("Give %s a present! (%d remaining)" % (name, total_presents - given))
        print("All presents presented!")
