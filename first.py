acno=int(input("enter your account no.="))
if acno==2026:
    pwd=int(input("enter your pasword.="))
    if pwd==1005:
        print("welcome")
    else:print("bhidcom")
else:
    print("wrong acno no.")
m=int(input("enter meter bill="))
if m<0:
    print("invalid meter reading")
elif m>0 and m<=100:
        print("bill in rs=",m*5)
elif m>100 and m<=500:
   print("bill in rs=",m*7)
elif m>500 and m<=1000:
     print("bill in rs=",m*9)
elif m<1000:
     print("bill in rs=",m*15)
bs=int(input("Enter salery="))
if bs>=10000 and bs<=20000:
   hra=(bs*5/100)
   ds=(bs*10/100)
   print("Salery=",bs+hra+ds)
a=1
while a<=10000:
    print(a)
    a=a+1
a=10
while a>=1:
    print("harshit")
    

    

           

      