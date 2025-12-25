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

def product(n1, n2):
    q=n2
    prod="00000000"+q+"0"
    for i in range(8):
        acc=prod[0:8]
        prod_rev = prod[::-1]
        if(prod_rev[0]=='0' and prod_rev[1]=='1'):
            acc=add_sub(acc, n1,'1')
            prod=acc+prod[8:16]
        if(prod_rev[0]=='1' and prod_rev[1]=='0'):
            acc=add_sub(acc, n1,'0')
            prod=acc+prod[8:16]
        prod=prod[0]+prod[0:16]
    return(prod[8:16])

print("Product=", product('11111011','00000111'))


