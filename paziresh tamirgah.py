




from math import ceil

faktor=[]

while True:
    name=input("name:")
    print(f"{name} be tamirgah amoo ali khosh amadi")

    menu_tamirgah=input("1.taviz_roghan 2.tamir_girbox 3.tamir_motor 4.exit")

    while True:
        match menu_tamirgah:
            case "1":
                menu_taviz_roghan=input("1.roghan_irani 5000000 2.roghan_khareji 8000000")
                match menu_taviz_roghan:
                    case "1":
                        tedad_roghan_irani=int(input("tedad_roghan_irani:"))
                        mohasebeh_tedad_roghan_irani=tedad_roghan_irani*5000000
                        faktor.append(mohasebeh_tedad_roghan_irani)
                        print(faktor)
                        break

                    case "2":
                        tedad_roghan_khareji=int(input("tedad_roghan_khareji:"))
                        mohasebeh_tedad_roghan_khareji=tedad_roghan_khareji*8000000
                        faktor.append(mohasebeh_tedad_roghan_khareji)
                        print(faktor)
                        break

            case "2":
                    mohasebeh_tamir_girbox=10000000
                    faktor.append(mohasebeh_tamir_girbox)
                    print(faktor)
                    break

            case "3":
                    mohasebeh_tamir_motor=20000000
                    faktor.append(mohasebeh_tamir_motor)
                    print(faktor)
                    break

            case "4":
                  print("merc ke ma ro entekhab kardid")
                  break
             
             
             

             
                
                    
                        
                        
                        