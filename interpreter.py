soubor = open("./main.cmm")

word = soubor.readline()

commandList = word.split("[")
command = commandList[0]
parameter = commandList[1][1:-2]

if command == "psanicko":
    print(parameter)
else:
    print("nefacha ti to ")