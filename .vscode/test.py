count = 0;
largest = 0;
smallest = None;
total = 0;

while  True :
    number = input("Enter the number : ");

    if number == 'done': 
        print("done");
        print(f"Count: {count} Total: {total} largest: {largest} smallest: {smallest}")
        exit();
    num = int(number);
    count = count + 1;
    total = total + num;
    if num > largest:
        largest = num;
    if smallest is None or smallest > num:
        smallest = num;

