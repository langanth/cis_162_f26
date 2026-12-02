# w -> write mode
# write mode allows you to create
# a file if it does not exist.
# Otherwise it will overwrite the content in that file
file = open("write.txt", "w")
#file.write("Hello world!")
file.write("Goodbye!")
file.close()

"""
a -> append mode
if file doesn't exist, it gets created
if a file does exist, it will add directly to the
end of the file
"""
file = open("app.txt", "a")
file.write(str(3))
file.write("\n")
file.close()