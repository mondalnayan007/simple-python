string = (input("Enter your desired String : "))

vowels = 'aeiouAEIOU'
count = 0

for i in string:
    if i in vowels:
        count +=1
        print(i)
print(count)
    