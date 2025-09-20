def is_Palindromic(num):
    
    or_num = num
    rev_num = 0 

    while(num > 0):
        last_digit = num % 10
        rev_num = rev_num*10 + last_digit
        num = num // 10
       
    if(or_num == rev_num):
        print(f"{or_num} is Palindromic.")
    else:
        print(f"{or_num} is not Palindromic.")


num = int(input("Enter the number: "))
is_Palindromic(num)
