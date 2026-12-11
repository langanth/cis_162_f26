counter = 0
while counter < 7:
    print(counter)
    if counter > 8:
        print("hello!")
        if counter < 4:
            print("Hi!")
        else:
            print("Goodbye!")
    else:
        print("Low!")
    if counter == 5:
        print("Done!")
        break
    counter += 1
print(counter)


a = 5.0
b = 2
print(a/b, a//b)