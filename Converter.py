def NumSysConverter():
    hex_chars = "0123456789ABCDEF"
    while True:
        print("Calculate Bin <-> Dec <-> Hex")
        select = input("\n1. Binary \n2. Decimal \n3. Hexadecimal")
#------------------Binar-------------   
        if select == "1":
            print("---------------")
            print("Binary: \n1. From BIN to DEC \n2. From BIN to HEX ")
            select_bin = input("Select Number: ")            
            if select_bin == "1":
                decbin_inpt = input("BIN to DEC: ")
                result_bin = 0
                power_bin = 0
                
                for digit in decbin_inpt[::-1]:
                    if digit == "1":
                        result_bin += 2 ** power_bin
                    power_bin += 1
                print(f"Result: {result_bin} DEC \n")
                    
            elif select_bin == "2":
                hexbin_inpt = input("BIN to HEX: ")
                dec_value = 0
                power_bin = 0
                    
                for digit in hexbin_inpt[::-1]:
                    if digit == "1":
                        dec_value += 2 ** power_bin
                    power_bin += 1
                    
                result_bin = ""
                while dec_value > 0:
                        remainder = dec_value % 16
                        result_bin += hex_chars[remainder]
                        dec_value //= 16
                print(f"Result: {result_bin[::-1]} HEX\n")
            else:
                print("Wrong Number")                
#------------------Decimal-------------                                      
        elif select == "2":
            print("---------------")
            print("Decimal: \n1. From DEC to BIN \n2. From DEC to HEX ")
            select_dec = input("Select Number: ")
            if select_dec == "1":
                bindec_inpt = int(input("DEC to BIN: "))
                result = ""
                
                while bindec_inpt > 0:
                    result += str(bindec_inpt % 2)
                    bindec_inpt //= 2
                print(f"Result:  {result[::-1]} BIN\n")
            elif select_dec == "2":
                hexdec_inpt = int(input("DEC to HEX: "))
                result = ""
                    
                while hexdec_inpt > 0:
                        remainder = hexdec_inpt % 16
                        result += hex_chars[remainder]
                        hexdec_inpt //= 16
                print(f"Result: {result[::-1]} HEX\n")
            else:
                print("Wrong Number")       
#------------------Hexadecimal-------------       
        elif select == "3":
            print("---------------")
            print("Hexadecimal: \n1. From HEX to BIN \n2. From HEX to DEC ")
            select_hex = input("Select Number: ")  
                
            if select_hex == "1":
                binhexinpt = input("HEX to BIN: ").upper()
                dec_value = 0
                power = 0 
                #HEX in dec_value 
                for digit in binhexinpt[::-1]:
                    value = hex_chars.index(digit)
                    dec_value += value * (16 ** power)
                    power += 1
                #Result
                result_hex = ""
                while dec_value > 0:
                    remainder = dec_value % 2
                    result_hex += hex_chars[remainder]
                    dec_value //= 2
                print(f"{result_hex[::-1]} BIN\n")
            elif select_hex == "2":
                dechexinpt = input("HEX to DEC: ").upper()
                result_hex = 0
                power_hex = 0 
                    
                for digit in dechexinpt[::-1]:
                    value = hex_chars.index(digit)
                    result_hex += value * (16** power_hex)
                    power_hex += 1
                print(f"{result_hex} DEC\n")
            else:
                print("Wrong Number")
        else:
            print("Wrong Number")   
NumSysConverter()
