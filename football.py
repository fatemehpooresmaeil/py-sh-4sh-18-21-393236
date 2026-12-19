




import random

bazi=[]

a=["germany","spain","england"]

b=["japan","turkey","iran"]

for i in range(3):
    res_1=random.choice(a)
    a.remove(res_1)

    res_2=random.choice(b)
    b.remove(res_2)

    bazi_1=[]
    bazi_1.append(res_1)
    goal_1=random.randint(0,11)
    bazi_1.append(goal_1)
    bazi_1.append(res_2)
    goal_2=random.randint(0,11)
    bazi_1.append(goal_2)

    print(bazi_1)
    print("*"*30)
    bazi.append(bazi_1)
    print(bazi)
    
