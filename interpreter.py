with open("./main.cmm", 'r') as soubor:
    
    
    for line in soubor:
        word = line.strip()
        if not word:
            continue
            
        try:
            commandList = word.split("[", 1) 
            
          
            if len(commandList) != 2:
                command = commandList[0].strip()
                print(f"Upozornění: Příkaz '{command}' nemá parametr v hranatých závorkách.")
                continue
            
            command = commandList[0].strip()
            
       
            cleaned_param_part = commandList[1].strip().rstrip(')')
            
            
            parameter = cleaned_param_part.strip().strip('\'"')

            if command == "psanicko":
                
                print(parameter)
                
            else:
                
                print(f"Neznámý příkaz: '{command}'")
                
        except Exception:
            # print(f"Chyba při zpracování řádku: '{line.strip()}'")
            pass