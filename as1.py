#Question 1
text = input()
print("".join(sorted(text)))


#Question 2
a = int(input())
b= int(input())
print(f"{a} + {b} is {a + b}")
print(f"{a} - {b} is {a - b}")
print(f"{a} * {b} is {a * b}")
print(f"{a} / {b} is {a / b}")
print(f"{a} % {b} is {a % b}")
print(f"{a} ^ {b} is {a ** b}")

#Question 3
n = int(input())
result ={}
for i in range(1, n+1):
    result[i]=i*i
print(result)


#Question 4
n = int(input())

total = n * (n + 1) // 2

print(f"The sum of the first {n} positive integers is {total}")


#Question 5
s =input().lower()
vowels ="aeiou"
count =0
for ch in s:
    if ch in vowels:
        count+=1
        
print(f"Number of vowels: {count}")


#Question 6
total = 0

while True:
    x = input()

    if x == "0":
        print(f"The grand total is {total}")
        break

    try:
        total += float(x)
        print(f"The total is now {total}")
    except:
        print("That wasn’t a number.")


#Question 7
def custom_encoder(text):
    reference_string = 'abcdefghijklmnopqrstuvwxyz'
    return [ reference_string.find(c.lower()) for c in text]



#Question 8
class Person:
    def __init__(self, name):
        self.name=name

    def hello(self):
        print(f"Hello, my name is {self.name}")
        


#Question 9
class Restaurant:
    def __init__(self,name,cuisine_type):
        self.name=name
        self.cuisine_type=cuisine_type
    
    def describe_restaurant(self):
        print(f"{self.name} serves wonderful {self.cuisine_type}.")
    
    
    def open_restaurant(self):
        print(f"{self.name} is open. Come on in!")



#Question 10
class User:
    def __init__(self, first_name, last_name, username, email, location):
        self.first_name = first_name
        self.last_name = last_name
        self.username = username
        self.email = email
        self.location = location
        
    def describe_user(self):
        print(f"Name: {self.first_name} {self.last_name}")
        print(f"Username: {self.username}")
        print(f"Email: {self.email}")
        print(f"Location: {self.location}")

    def greet_user(self):
        print(f"Welcome back {self.username}!")







#Question 11
def combine_lists(list1, list2):
    combined = []
    i = 0
    j = 0
    

    while i < len(list1) and j < len(list2):
        if list1[i] < list2[j]:
            combined.append(list1[i])
            i += 1
        else:
            combined.append(list2[j])
            j += 1
            
    while i < len(list1):
        combined.append(list1[i])
        i += 1
        
    while j < len(list2):
        combined.append(list2[j])
        j += 1
        
    return combined

