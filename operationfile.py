#reading
file = open("Codingal.txt", "r")
print(file.read())
file.close()
#opening file and reading the first 8 characters
file = open("Codingal.txt", "r")
print("\n Read in parts \n")
print(file.read(8))
file.close()

#appening ur name into the file
file = open("Codingal.txt", "a")
file.write("HI IM AN INDIAN AND I AM 67YEARS OLD")
file.close()