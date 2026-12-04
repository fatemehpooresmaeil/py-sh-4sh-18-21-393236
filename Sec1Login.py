






while True:
    user=input("username:")

    if user.isalpha():
        print("user taeed hast")
        break
    else:
        print("user dorost ra vared kon")

while True:
        password=input("password:")
        
        if password == "" or password ==" " or password =="  ":
            print("password khod ra vared konid")
        

        elif password.isalnum()==True:
            print("password mored taeei hast")
            break
        
        else:
            print("ramz eshtebah ast")
                

