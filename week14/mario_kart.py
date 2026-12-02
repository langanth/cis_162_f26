import csv

def import_data(file_name, line):
    output = []
    with open(file_name, "r", newline=line) as file:
        data = csv.reader(file, delimiter=',')
        for i in data:
            output.append(i)
    return output

def populate(d, data, header=True):
    for i in data:
        if header:
            header = False
            continue
        d[i[1]] = {
            "Rank": int(i[0]),
            "R1": [int(i[2]), int(i[3])],
            "R2": [int(i[4]), int(i[5])],
            "R3": [int(i[6]), int(i[7])],
            "R4": [int(i[8]), int(i[9])]
        }

def calculate_total(results, driver):
    data = results.get(driver)
    total = 0
    if data:
        for k, v in data.items():
            if k == "Rank":
                continue
            total += data[k][1]
    return total

def calculate_consistency(results, driver):
    data = results.get(driver)
    total = 0
    vals = []
    if data:
        for k, v in data.items():
            if k == "Rank":
                continue
            val = data[k][1]
            vals.append(val)
            total += val
    avg = total / 4
    for i in range(len(vals)):
        vals[i] = (vals[i] - avg) ** 2
    sum_squares = sum(vals)
    return (sum_squares / len(vals)) ** .5


if __name__ == "__main__":
    """
        overall result
        name
        Each Race:
            position
            points
        overall points
    """
    st = "mario_kart_grand_prix_24_racers.csv"
    data = import_data(st, '\n')
    #print(data)
    results = {}
    populate(results, data)
    yoshi = calculate_total(results, "Yoshi")
    yoshi_con = calculate_consistency(results, "Yoshi")
    #calculate_total(results["Yoshi"])
    print(yoshi)
    print(yoshi_con)
    print(calculate_consistency(results, "Mario"))