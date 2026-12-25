n= int(input( "Enter  a  number"))

def print_fact(n):
    fact=1
    for i in range(1,n+1):
         
         fact=fact*i
    print(" The  factorial  of  number" ,n ,"=",fact)
    
print_fact(n)