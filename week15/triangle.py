
def make_triangle(layers):
    st = ''
    for i in range(1, layers + 1):
        st += str(i) * i
        st += '\n'
    print(st)

if __name__ == "__main__":
    make_triangle(3)
    make_triangle(5)