






from os import system

list_info=[]

while True:
    list_nomre=[]

    name=input("name ro bezan: ")

    while name=="" or name.isspace()==True:
        system("cls")
        print("name format ok nist")
        name=input("name ro bezan: ")

    print("name ok hast")
    list_info.append(name)

    phone=input("phone ro bezan: ")

    while phone=="" or phone.isspace()==True or len(phone)!=11 or phone.isdigit()!=True or phone.startswith("09")!=True:
        system("cls")
        print("phone format ok nist")
        phone=input("phone ro bezan: ")

    print("phone ok")
    list_info.append(phone)

    code_melli=input("codemelli: ")

    while code_melli=="" or code_melli.isspace()==True or len(code_melli)!=10 or code_melli.isdigit()!=True:
        system("cls")
        print("codemelli ok nist")
        code_melli=input("codemelli: ")

    print("code melli ok")
    list_info.append(code_melli)

    while True:
        py_nomre=input("nomre py: ")

        if py_nomre.isdigit()!=True:
            print("format nomre py wrong")
            continue

        py_nomre=int(py_nomre)

        if py_nomre>100 or py_nomre<0:
            print("format nomre py wrong")
            continue
        else:
            break

    while True:
        html_css_nomre=input("nomre html css: ")

        if html_css_nomre.isdigit()!=True:
            print("format html css wrong")
            continue

        html_css_nomre=int(html_css_nomre)

        if html_css_nomre>100 or html_css_nomre<0:
            print("format html css wrong")
            continue
        else:
            break

    list_nomre.append("python")
    list_nomre.append(py_nomre)
    list_nomre.append("html css")
    list_nomre.append(html_css_nomre)

    list_info.append(list_nomre)

    print(list_info)
    print("*"*30)
    print(list_nomre)
