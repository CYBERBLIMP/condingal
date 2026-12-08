n = int(input("how many characters to preview? "))
file = open(r"C:\Users\hp\OneDrive\Desktop\condingal\python\codingal.txt" , "r")
print(file.read(n))
file.close() 

file = open(r"C:\Users\hp\OneDrive\Desktop\condingal\python\codingal.txt" , "r")
line = file.readlines()
file.close()
print("total lines:", len(line))
for i in range (len(line)):
    print("line", i+1, ":", line[i].strip())



word = input(" skip line starting with: ")
file = open 
(r"C:\Users\hp\OneDrive\Desktop\condingal\python\codingal.txt" , "r")
for line in file:
    if line.startswith(word):
        print("skip ->", line.strip())
    else:
        print("keep ->", line.strip())
file.close()
print()

file = open
(r"C:\Users\hp\OneDrive\Desktop\condingal\python\codingal.txt" , "r")
lines = file.readlines()
file.close()
out = open 
(r"C:\Users\hp\OneDrive\Desktop\condingal\python\condingalupdated.txt", "w")
for i in range(0, len(lines), 2):
    out.write(lines[i])
out.close()
print("odd lines saved to condingalupdated.txt")