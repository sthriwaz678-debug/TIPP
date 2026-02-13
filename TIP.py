def calctip(billamount,tipperc):
    tip = billamount * tipperc /100
    return tip
bill = int(input("enter your bill"))
percent = int(input("enter the percent you want to tip")) #i dont tip any one
tip = calctip(bill,percent)
print("tip u will give the waiter is",tip)
