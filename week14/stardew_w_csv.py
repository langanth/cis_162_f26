import csv

class Crop:

    def __init__(self, name, ty, seasons, growth, regrow, sell, cost):
        self.name = name
        self.ty = ty
        self.seasons = seasons
        self.growth = growth
        self.regrow = regrow
        self.sell = sell
        self.cost = cost

if __name__ == "__main__":

    output = []

    #with open('stardew-crops.csv', 'r') as file:
    with open("stardew-crops.csv", "r", newline="\n") as file:

        #data = file.readlines()
        data = csv.reader(file, delimiter=',')
        header = True
        for row in data:
            if header:
                header = False
                continue

            print(row)
            for r in range(len(row)):
                if row[r] == '':
                    row[r] = -1
                elif row[r].isdigit():
                    row[r] = int(row[r])
            #print(new_st)
            print(row)
            output.append(row)
    inventory = {}
    for i in output:
        c = Crop(i[1], i[2], i[3], i[4], i[5], i[6], i[7])
        inventory[c.name] = c
    print(inventory)