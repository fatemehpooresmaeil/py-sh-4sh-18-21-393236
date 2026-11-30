






resid=[]

while True:
    print("welcome to mehr restooran")

    menu_mehr_restooran=input("1.nimroo 300000 2.omlet 350000 3.sosis_tokhmemorgh 400000 4.exit")
    while True:
        match menu_mehr_restooran:
            case "1":
                tedad_nimroo=int(input("tedad_nimroo:"))
                mablagh_nimroo=tedad_nimroo*300000*1.1
                resid.append(mablagh_nimroo)
                print(resid)
                break


            case "2":
                tedad_omlet=int(input("tedad_omlet:"))
                mablagh_omlet=tedad_omlet*350000*1.1
                resid.append(mablagh_omlet)
                print(resid)
                break


            case "3":
                tedad_sosis_tokhmemorgh=int(input("tedad_sosis_tokhmemorgh:"))
                mablagh_sosis_tokhmemorgh=tedad_sosis_tokhmemorgh*400000*1.1
                resid.append(mablagh_sosis_tokhmemorgh)
                print(resid)
                break


            case "4":
                print(sum(resid))
                break





            
            
