#it = 4
it=10
while it>1:
    if it == 9 :
        it=it-1
        continue ### it continues so need to add above decrement as it skips that iteration entirely
    if it == 3: #it !=3:
        break
    print(it)
    it=it-1
    #print(it) # it will run infinite  , how to stop
    #it=it-1 # reduce number so a condition is here

print("while loop ends here")