# count occurences
numbers=[10,20,10,30,10,40]
count=0
for num in numbers:
    if num ==10:
        count=count+1
print("total:",count)


print("---------next question---------")
#print even position elements
numbers1=[1,2,3,4,5,6]
for i in range(len(numbers1)):
    if i%2!=0:
        print("positon:",numbers1[i])


print("---------next question---------")

#elements greater than average
numbers3=[5,10,15,20,25]
total=5+10+15+20+25
average=total//5
for num in numbers3:
    if num>average:
        print(num)

print("---------next question---------")

#create a square list

numbers4=[1,2,3,4,5]
square=[]
for num in numbers4:
    square.append(num*num)
print(square)

print("---------next question---------")

#find the second largest number
numbers5=[10,20,30,40,50]
largest=numbers5[0]
second_largest=numbers5[0]
for num in numbers5:
    if num>largest:
        second_largest=largest
        largest=num
    elif num>second_largest:
        second_largest=num
print(second_largest)

print("---------next question---------")

#remove dulicates

numbers6=[10,20,10,30,20,40]
unique_list=[]
for num in numbers6:
    if num not in unique_list:
        unique_list.append(num)
print(unique_list)

print("---------next question---------")

#sum of odd numbers

numbers7=[10,15,20,25,30]
total=0
for num in numbers7:
    if num%2!=0:
        total=total+num
print(total)    


print("---------next question---------")


#seperate positive and negative numbers

numbers8=[5,-2,8,-4,10,-1]
positive=[]
negative=[]
for num in numbers8:
   if num>0:
        positive.append(num)
   elif num<0:    
        negative.append(num)
print(positive)
print(negative) 


print("---------next question---------")

#print elements in reverse order
  
numbers9=[10,20,30,40,50]
for i in range (len(numbers9)-1,-1,-1):
    print(numbers9[i],end=" ")
print()


print("---------next question---------")

#  print alternative elements

numbers10=[1,2,3,4,5,6,7,8]
for i in range(0,len(numbers10),2):
    print(numbers10[i],end=" ")
print()


print("---------next question---------")

#swap first and last elements

numbers11=[10,20,30,40,50]
numbers11[0],numbers11[-1]=numbers11[-1],numbers11[0]
print(numbers11)

print("---------next question---------")

#replace every elements with double range

numbers12=[2,4,6,8,10]
for i in range(len(numbers12)):
    numbers12[i]=numbers12[i]*2
    print(numbers12[i],end=" ")
print() 



print("---------next question---------")

#print specific index elements

numbers13=[10,20,30,40,50]
for i in range(len(numbers13)):
    if i==1 or i==3 or i==4:
        print(numbers13[i])


print("---------next question---------")

#reverse a list

numbers14=[1,2,3,4,5,6]
reverse_new=[]
for i in range(len(numbers14)-1,-1,-1):
    reverse_new.append(numbers14[i])
print(reverse_new)

print("---------next question---------")

#find the smallest elements and its index
numbers15=[10,5,20,8,30,15]
smallest=numbers15[0]
index=[0]
for i in range(len(numbers15)):
      if numbers15[i] < smallest:
        smallest=numbers15[i]
        smallest_index=i
print("smallest number:",smallest)
print("smallest_index:",smallest_index)     


  






























