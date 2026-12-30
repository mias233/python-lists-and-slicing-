name = "YASWANTH"

print(name[0:4])

#postive indexing 
print("positive indexing")
print(name[0])  
print(name[1])  
print(name[2])  
print(name[3])

# neagtive indexing 
print("neagtive indexing")
print(name[-1])
print(name[-2])
print(name[-3])


#basic sliicing 
print("Basic slicing")
print(name[1:4])
print(name[0:3])
print(name[2:5])

#not giving the starting index
print("not given the start index,soo it will consider as 0 as starting index")
print(name[:3])

#not giving the stop option 
print("not given the stop index,soo it continues until the last element ")
print(name[2:])

# step methoda allows u to skip the elements 
print("here i have used two types of slicing")
print(name[0:7:2])
print(name[::2])
print(name[::3])

#Reverse slicing
print("this performes reverse slicing")
print(name[::-1])


#Slicing and modifying lists

print("this is like slicing and modifing lisits")
numbers = [10, 20, 30, 40, 50]
numbers[1:3] = [100, 200]
print(numbers)
