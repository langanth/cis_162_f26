# w -> write mode
# write mode allows you to create
# a file if it does not exist.
# Otherwise it will overwrite the content in that file
file = open("write.txt", "w")
#file.write("Hello world!")
file.write("Goodbye!")
file.close()

file = open("app.txt", "a")
file.write(str(3))
file.write("\n")
file.close()