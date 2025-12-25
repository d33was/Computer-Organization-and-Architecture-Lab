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

set='' 
carry=''   
option=input("Select: 1.Addition 2.Subtraction\n")
if(option=='1'):
    set='0'
if(option=='2'):
    set='1'

carry=set

num1=input("Enter first number: ")
num2=input("Enter second number: ");

num1=num1[::-1]
num2=num2[::-1]

s=''
for i in range(8):
    sum=XOR(XOR(num1[i],XOR(num2[i], set)), carry)
    s+=sum
    carry=OR(OR(AND(num1[i],XOR(num2[i], set)), AND(num1[i],carry)), AND(XOR(num2[i], set), carry))

s=s[::-1]
print(s)

