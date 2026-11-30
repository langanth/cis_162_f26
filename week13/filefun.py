
# opening a file in read mode
file = open("nemik.txt", "r")
#content = file.read()
#content = file.readline()
#print(content)
#content = file.readline()
#print(content)
#print(type(content))
txt = file.readline()
while txt:
    print(txt.strip()) # removes "\n"
    txt = file.readline()
file.close()


file = open("nemik.txt", "r")
lines = file.readlines()
print(lines)

for l in lines:
    print(l.strip())
    print()

file.close()