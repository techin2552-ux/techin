def head(g):
    if g == 'Vandal':
        return 160
    elif g == 'Spectre':
        return 78
    elif g == 'Sheriff':
        return 159

def body(g):
    if g == 'Vandal':
        return 40
    elif g == 'Spectre':
        return 26
    elif g == 'Sheriff':
        return 55

def leg(g):
    if g == 'Vandal':
        return 34
    elif g == 'Spectre':
        return 22
    elif g == 'Sheriff':
        return 46

def calculate():
    ophp = 100
    myhp = 100
    countdamage = 0
    counthead = 0
    countbody = 0
    countleg = 0
    countmiss = 0
    consecutive_miss = 0
    opdamage = 40

    gun = input()  
    if gun == 'Vandal':
        myshield = 20
    else:
        myshield = 50
    opshield = 50

    result = None 

    i = 0
    while i < 4:
        action = input()  
        if action != 'Head shot' and action != 'Body shot' and action != 'Leg shot' and action != 'Miss':
            break

        if action == 'Head shot':
            dmg = head(gun)
            counthead = counthead + 1
            consecutive_miss = 0
        elif action == 'Body shot':
            dmg = body(gun)
            countbody = countbody + 1
            consecutive_miss = 0
        elif action == 'Leg shot':
            dmg = leg(gun)
            countleg = countleg + 1
            consecutive_miss = 0
        else:  
            dmg = 0
            countmiss = countmiss + 1
            consecutive_miss = consecutive_miss + 1

        if consecutive_miss == 3:
            print('You lose')
            result = 'You lose'
            break

        raw = dmg
        if opshield > 0:
            if dmg > opshield:
                dmg = dmg - opshield
                opshield = 0
                ophp = ophp - dmg
            else:
                opshield = opshield - dmg
        else:
            ophp = ophp - dmg

        countdamage = countdamage + raw

        if ophp <= 0:
            print('Victory')
            result = 'Victory'
            break

        print('Enemy shoot back')

        if myshield > 0:
            if opdamage > myshield:
                over = opdamage - myshield
                myshield = 0
                myhp = myhp - over
            else:
                myshield = myshield - opdamage
        else:
            myhp = myhp - opdamage

        if myhp <= 0:
            print('You lose')
            result = 'You lose'
            break

        i = i + 1

    if result is None:
        if ophp > 0:
            print('You lose')
            result = 'You lose'
        else:
            print('Victory')
            result = 'Victory'

    print('You Deal', countdamage, 'Damage!')
    print('Head:', counthead)
    print('Body:', countbody)
    print('Leg:', countleg)
    print('Miss:', countmiss)

calculate()