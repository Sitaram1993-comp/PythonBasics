" print  numbers  from  5  to  1  using  function"
def calc_sum(n) :
    if(n==0):
        return
    print(n)
    calc_sum(n-1)
    
calc_sum(5)