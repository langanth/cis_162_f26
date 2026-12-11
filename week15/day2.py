try:
    # Attempts to run code here
    pass
except:
    # Executes when try fails or raises
    # an exception
    pass    
else:
    # dependent on the try block successfully
    # executing its task (aka no exceptions raised)
    pass
finally:
    # will always execute
    # clean up or closing operations
    pass

if __name__ == "__main__":
    a, b = 1, 2
    lst = [1, 2, 3, 'a', 'b']
    data = {'letters': ['a', 'b', 'c'], 'numbers': [1,2,3]}

    # st = a + '1'
    st = str(a) + '1'
    print(st)
    greeting = "hello there's a sandwhich over \"there\" and 'potato'"
    print(greeting)

    print(type(data['letters'][0]))
    
    x = lst[1]
    y = lst[1:2]
    print(x, y)
    words = ['these', 'are', 'words']
    print(words[1][1])
    print(words[1:2])
    isolate = words[1:2]
    print(isolate)
    print(isolate[0])
    print(isolate[0][0])

    for i in range(1, 5, 2):
        print(i)

    for i in range(5, 1, -1):
        print(i)