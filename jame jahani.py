




import random

bazi1=[]
bazi2=[]
bazi3=[]
bazi4=[]
bazi5=[]
bazi6=[]


while True:
    teams1=["germany", "spain", "england"]

    teams2=["japan", "turkey","iran"]

    teams3=["argentina", "mexico", "brazil"]

    teams4=["egypt", "morocco", "senegal"]


    bazi_1_team1=random.choice(teams1)
    teams1.remove(bazi_1_team1)

    bazi_1_team2=random.choice(teams2)
    teams2.remove(bazi_1_team2)

    bazi1.append(bazi_1_team1)
    bazi1.append(bazi_1_team2)

    print("bazi aval.")
    print(bazi1)
    print("*"*20)



    bazi_2_team1=random.choice(teams1)
    teams1.remove(bazi_2_team1)

    bazi_2_team2=random.choice(teams2)
    teams2.remove(bazi_2_team2)

    bazi2.append(bazi_2_team1)
    bazi2.append(bazi_2_team2)
    print("bazi dovom.")
    print(bazi2)
    print("*"*30)



    bazi_3_team1=random.choice(teams1)
    teams1.remove(bazi_3_team1)

    bazi_3_team2=random.choice(teams2)
    teams2.remove(bazi_3_team2)

    bazi3.append(bazi_3_team1)
    bazi3.append(bazi_3_team2)
    print("bazi sevom.")
    print(bazi3)
    print("*"*30)
    

    bazi_1_team3=random.choice(teams3)
    teams3.remove(bazi_1_team3)

    bazi_1_team4=random.choice(teams4)
    teams4.remove(bazi_1_team4)

    bazi4.append(bazi_1_team3)
    bazi4.append(bazi_1_team4)

    print("bazi chaharom.")
    print(bazi4)
    print("*"*20)



    bazi_2_team3=random.choice(teams3)
    teams3.remove(bazi_2_team3)

    bazi_2_team4=random.choice(teams4)
    teams4.remove(bazi_2_team4)

    bazi5.append(bazi_2_team3)
    bazi5.append(bazi_2_team4)
    print("bazi panjom.")
    print(bazi5)
    print("*"*30)



    bazi_3_team3=random.choice(teams3)
    teams3.remove(bazi_3_team3)

    bazi_3_team4=random.choice(teams4)
    teams4.remove(bazi_3_team4)

    bazi6.append(bazi_3_team3)
    bazi6.append(bazi_3_team4)
    print("bazi sheshom.")
    print(bazi6)
    break






    