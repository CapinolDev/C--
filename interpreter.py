soubor = open("./main.cmm")
pocetRadku = 0
celejSoubor = soubor.read()
for line in celejSoubor:
    pocetRadku += 1


print(pocetRadku)
for i in range(0,2):

    word = soubor.readline()

    commandList = word.split("[")
    command = commandList[0]
    parameter = commandList[1][1:-2]

    if command == "psanicko":
        print(parameter)
    else:
        print("nefacha ti to ")