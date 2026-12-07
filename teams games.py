




import random

bazi1=[]
bazi2=[]
bazi3=[]


while True:
    teams1=["germany", "spain", "argentina"]

    teams2=["japan", "mexico","iran"]
    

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
    print(bazi2)
    print("*"*30)



    bazi_3_team1=random.choice(teams1)
    teams1.remove(bazi_3_team1)

    bazi_3_team2=random.choice(teams2)
    teams2.remove(bazi_3_team2)

    bazi3.append(bazi_3_team1)
    bazi3.append(bazi_3_team2)
    print(bazi3)
    break





    