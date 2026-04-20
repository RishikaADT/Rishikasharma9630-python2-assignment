# create and access set element
set1=( 10,20,30,40,50,)
set2=(20,48,10,30,60,)

print("set1:", set1)
print("set2:",set2)

# union of the element 
print("union:", set1.union(set2))
 
 # intersection of the element
print("intersection:", set1 .intersecion(set2))

# difference of the element
print("diffrence (set1-set2 ):", set1.diffrence(set2))
