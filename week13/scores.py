
with open("scores.txt", "r") as file:
    data = file.readlines()
    print(data)
    hw1_tot = 0
    hw2_tot = 0
    hw3_tot = 0
    header = True
    for d in data:
        if header:
            header = False
        else:
            row = d.strip()
            tokenize = row.split(',')
            print(tokenize)
            hw1_tot += int(tokenize[1])
            hw2_tot += int(tokenize[2])
            hw3_tot += int(tokenize[3])
print(hw1_tot, hw2_tot, hw3_tot)
students = len(data) - 1
hw1_a = hw1_tot / students
hw2_a = hw2_tot / students
hw3_a = hw3_tot / students
avgs = f'HW1={hw1_a:.2f}%, HW2={hw2_a:.2f}, HW3={hw3_a:.2f}%'
print(f'HW1={hw1_a:.2f}%, HW2={hw2_a:.2f}, HW3={hw3_a:.2f}%') 
file = open("scores.txt", "a")
file.write("\n")
file.write(avgs)
file.close()