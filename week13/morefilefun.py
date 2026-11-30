
with open("nemik.txt", "r") as file:
    lines = file.readlines()
    count = 0
    word = input('Please enter the word you are searching for: ')
    for l in lines:
        text = l.lower()
        w = word.lower()
        count += text.count(w)
    print(count)
print('Processing Done!')