def AND(a,b):
    if(a=='1' and b=='1'):
        return '1'
    else:
        return '0'

def OR(a,b):
    if(a=='1' or b=='1'):
        return '1'
    else:
        return '0'
    
def XOR(a,b):
    if(a=='1' and b=='1'):
        return '0'
    elif(a=='0' and b=='0'):
        return '0'
    else:
        return '1'


def add_sub(num1, num2, set):

    carry=set
    s=''

    num1=num1[::-1]
    num2=num2[::-1]

    for i in range(8):
        sum=XOR(XOR(num1[i],XOR(num2[i], set)), carry)
        s+=sum
        carry=OR(OR(AND(num1[i],XOR(num2[i], set)), AND(num1[i],carry)), AND(XOR(num2[i], set), carry))
    s=s[::-1]
    return(s)

def divide(n1, n2):
    flag = '1'
    q=n1
    prod="00000000"+q
    for i in range(8):
        acc=prod[1:9]
        acc=add_sub(acc, n2, flag)
        if(acc[0]=='0'):
            prod=acc+prod[9:16]+"1"
            flag = '1'
        elif(acc[0]=='1' and i==7):
            prod=add_sub(acc, n2, '0')+prod[9:16]+"0"
        else:
            prod=acc+prod[9:16]+"0"
            flag = '0'
    return(prod[0:8], prod[8:16])

remainder, quotient = divide('00000111','00000011')
print("Quotient=", quotient, "Remainder=", remainder)


