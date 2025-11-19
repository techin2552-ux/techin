word = input()
collect = []
count = 0
def rule1(word):
    global count
    global collect
    if len(word) >= 8:
        count += 1
    else:
        collect.append(1)
def rule2(word):
    global count
    global collect
    for i in word:
        if i in 'abcdefghijklmnopqrstuvwxyz':
            count += 1
            break
    else:
        collect.append(2)
def rule3(word):
    global count
    global collect
    for j in word:
        if j in 'ABCDEFGHIJKLMNOPQRSTUVWXYZ':
            count += 1
            break
    else:
        collect.append(3)
def rule4(word):
    global count
    global collect
    for k in word:
        if k in '0123456789':
            count += 1
            break
    else:
        collect.append(4)
def rule5(word):
    global count
    global collect
    for l in word:
        if l in '-@_&':
            count += 1
            break
    else:
        collect.append(5)

rule1(word)
rule2(word)
rule3(word)
rule4(word)
rule5(word)

if count == 5:
    print('[0]')
else:
    print(collect)