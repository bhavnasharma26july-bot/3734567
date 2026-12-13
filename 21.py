grade={'sam':78,'john':99,'ram':23}
sam=grade.get('sam')
john=grade.get('john')
ram=grade.get('ram')
print(sam)
print(ram)
print(john)
avg=sam+john+ram/3
highestscorer=max(grade)
lowestscorer=min(grade)
print(lowestscorer)
print(avg)
answer=input('enter the name of student from sam,ram,john')
if answer=='sam':
    print(sam)
if answer=='sam':
    print(ram)
if answer=='sam':
    print(john)        
