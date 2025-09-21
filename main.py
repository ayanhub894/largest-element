def largest(a): 
    length = len(a) 
    if length == 1: 
        return a[0] 
    else: 
        return  max(a[0], largest(a[1:])) 
    
length = int(input("Enter the number of elements: ")) 
a = [] 
for i in range(length): 
    element = int(input(f"Enter element {i+1}: "))  
    a.append(element) 

print("The largest element is:", largest(a))