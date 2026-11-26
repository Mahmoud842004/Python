import re

handle = open('regex_sum_2460728.txt')

total = 0    
count = 0     


for line in handle:
    line = line.rstrip()   
    numbers = re.findall('[0-9]+', line)
    
    for num in numbers:
        total = total + int(num)
        count = count + 1

print('Count:', count)
print('Sum:', total)