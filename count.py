my_list =['a','b','c','a','a','b','a']
my_dict = {}
for count in my_list:
    my_dict[count] = my_dict.get(count,0)+1
print("Count :",my_dict)