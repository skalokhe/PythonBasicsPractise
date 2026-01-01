greeting = "Hello Sonal"
a=9
if a<4:#greeting == "Hello Sonal":
    print("condition matches")
    print("second line")
else:
    print("condition not matches")
    print("second line of Else")

print("if condition loop completed!!!")

### fOR LOOP
OBJ = [1.2,2,3,4,5,6,7]
for i in OBJ:
    print(i)
    print(i*2)

# sum of first 5 natural numbers 1+2+3+4+5 = 15
addition=0
for j in range(1,6): # similar to for (j=0,j<6;j++)
    print(j)
    addition=addition+j
print(addition)

#python incremets default in case now if you wantto add even i.e j+2 then?
print("**************************************************")
for k in range(1,16,2):
    print(k)
print("*******skipping first index*******************************************")
n=0
for m in range(0,9,2):
    print(m)
    n=n+m
print(n)

