import math

PRODUCTION_INPUT = 'vgbkdrqc'
TEST_INPUT = 'abcde'

def extend(s, step):
    return s + s[step-1:step*2-1][::-1]

def getpwd(s, pwd_start, pwd_length):
    step = 1
    while len(s) < pwd_start + pwd_length:
        s = extend(s, step)
        #print(step, s)
        step += 1
    return s[pwd_start-1: pwd_start-1+pwd_length]

print('Part 1 Test pwd = ', getpwd(TEST_INPUT, 60, 8))
print('Part 1 Prod pwd = ', getpwd(PRODUCTION_INPUT, 1279, 16))



'''
Voor ronde k vullen we
    L+k*(k-1)//2, L+k*(k+1)//2
    dit heeft lengte: k

def ronde(k):
    return L+k*(k-1)//2, L+k*(k+1)//2

Positie P wordt ingevuld in ronde k
    L + k*(k-1)//2 <= P < L + k*(k+1)//2
    k*(k-1) = 2*P - 2*L
    k*k - k - (2*P - 2*L) = 0

Dus:
    k = (1 + sqrt(1 + 8*P - 8*L)) / 2
    k = math.floor((1 + math.sqrt(1 + 8*P - 8*L)) / 2)

def f(P):
    k = math.floor((1 + math.sqrt(1 + 8*P - 8*L)) / 2)
    onder, boven = ronde(k)
    assert onder <= P < boven
    return k, onder, P, boven

Ronde k zorgt dat
    interval [k-1, 2*k-1[ wordt omgedraaid en gemapt op
        [L+k*(k-1)//2, L+k*(k+1)//2[

    Dus als L+k*(k-1)//2 <= P < L+k*(k+1)//2
    Stel dat 2*k-2 - Q = P - L+k*(k-1)//2 dan is waarde(P) = waarde(Q)

    k = math.floor((1 + math.sqrt(1 + 8*P - 8*L)) / 2)
    Q = 2*k-2 - P + L + k*(k-1)//2

'''


def back(L, P):
    k = math.floor((1 + math.sqrt(1 + 8*P - 8*L)) / 2)
    Q = 2*k-2 - P + L + k*(k-1)//2
    return Q

def multiback(L, P):
    while P >= L:
        P = back(L, P)
    return P

def pwd(seed, pwd_start, pwd_length):
    result = ''
    for i in range(pwd_start - 1, pwd_start - 1 + pwd_length):
        r = multiback(len(seed), i)
        result += seed[r]
    return result


print()
print('Part 1 TEST (new method) ->', pwd('abcde', 60, 8))
print('Part 1 PROD (new method) ->', pwd('vgbkdrqc', 1279, 16))

print()
print('Part 2 TEST ->', pwd('abcde', 100000000000000 + 60, 8))
print('Part 2 PROD ->', pwd('vgbkdrqc', 100000000000000 + 1279, 16))
