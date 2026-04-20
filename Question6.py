#Count how many vowels are in "Python Programming".


str = "Python Programming"
Vowels = "aeiouAEIOU"
count = 0

for char in str:
    if char in Vowels:
        count= count+1
    

print(count)