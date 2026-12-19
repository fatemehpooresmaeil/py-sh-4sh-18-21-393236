




import random


small_letter=["a","f","h","t","z"]
capital_letter=["D","F","R","S","N"]
symbol=["@","$","&","%","#"]
even_letters=["2","4","6","8","0"]
Odd_letters=["1","3","5","7","9"]

takhfif=[]

for i in range(0,4):

    res_1=random.choice(small_letter)
    res_2=random.choice(capital_letter)
    res_3=random.choice(symbol)
    res_4=random.choice(even_letters)
    res_5=random.choice(Odd_letters)

    takhfif.append(res_1)
    takhfif.append(res_2)
    takhfif.append(res_3)
    takhfif.append(res_4)
    takhfif.append(res_5)

print(takhfif)
