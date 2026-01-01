from codecs import make_identity_dict

values = [1,2,"Santosh",4,5]

print(values[0])

## List is data type that allows multiple values and can be different
## List data type is mutable unlike tuple (values assigned can be updated)

print(values[-1]) #Last index. #5

print(values[1:3]) # sub index

values.insert(4,"sonal") #insert at particular index
print(values)

values.append("Khedekar") ## add value to end

print(values)

values[3]= "Sonal" ##update alue at particular index

del values[2] # delete value

print(values)


##### Tuple same as List data type just that it is immutable , cannot be changed or updated

valtuple=(1,2,4.5, "Snlas",5)
print(valtuple)
print(valtuple[0])

#valtuple[2]="sonal" # updation not permitted
#print(valtuple)



##### Dictionary : unordered sequence of data of key-value pair of form. It is similar to the hash table type
#Dictionary are written in curly braces in  form of key : value

skdict = {1:"Sonal" ,2 : "Santosh" , 3 : "Khedekar", "age" : 44}
print(skdict)

print(skdict["age"]) # print value having key age
print(skdict[1]) #print value having key 1

dict ={"a" : 23,  5: "sonal", "c" : "khedekar"}
print(dict[5])

## empty dictionary and then pass values

dictempty = {}
print(dictempty)
dictempty["Firstname"] = "Medhansh"
dictempty["Lastname"] = "Khedekar"
dictempty["Age"] = 6
dictempty["gender"] = "Male"

print(dictempty)
