#Zip elements of tow list
s1 = {2,3,1}
s2 = {"b", "a", "c"}
s3 = list(zip(s1,s2))
print(s3)

#Zip elements of tow lists
#print elements ne by one, but elemntsm of 2nd list will be in reverse order
list1 = [10,20,30,40]
list2 = [100,200,300,400]
for x,y in zip (list1, list1[::-1]):
    print(x,y)
#Zip into dictionary 
stocks = ["reliance", "infosys", "tcs"]
prices = [217, 112, 267]

new_dict = {stocks: prices for stocks,prices in zip(stocks, prices)}
print(f"{new_dict}")