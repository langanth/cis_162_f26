

"""st = '     a b c     d e'
nst = st.split()
nst2 = st.split(' ')
print(nst)
print(nst2)"""

output = []
with open('stardew-crops.csv', 'r') as file:
    data = file.readlines()
    header = True
    for i in data:
        if header:
            header = False
            continue
        new_st = i.strip()
        #print(i)
        row = new_st.split(',')
        row = row[1:]
        row[3] = int(row[3])
        """if row[4] == '':
            row[4] = -1
        else:
            row[4] = int(row[4])
        row[5] = int(row[5])
        if row[6] == '':
            row[6] = -1
        else:
            row[6] = int(row[6])"""
        for r in range(len(row)):
            if row[r] == '':
                row[r] = -1
        #print(new_st)
        print(row)
        output.append(row)
