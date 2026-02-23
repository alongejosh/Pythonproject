import time

import datetime

import sys

user_balance = 151

trans1 = 'N/A'
trans2 = 'N/A'
trans3 = 'N/A'
trans4 = 'N/A'
trans5 = 'N/A'
trans6 = 'N/A'
trans7 = 'N/A'
trans8 = 'N/A'
trans9 = 'N/A'
trans10 = 'N/A'

print(datetime.datetime.now().replace(second=0, microsecond=0))

time.sleep(0.75)

print('''P.S The code is 1212.
Do not use caps.
You can only see your previous 10 transactions.''')
time.sleep(1)
print('Welcome to APF BANK INTERNATIONAL')
print(">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
time.sleep(1)
attempts = True
while attempts == True:
    attempt1 = input('Please enter PIN:')
    if attempt1 == '1212':
        print('<<<<SUCCESS>>>>')
        time.sleep(1)
        break
    else:
        print('INVALID PASSCODE')
        time.sleep(1)
        attempt2 = input('Please enter valid pin:')
        if attempt2 == '1212':
            time.sleep(1)
            print('<<<<SUCCESS>>>>')
            break

        else:
            print("INVALID PIN")
            time.sleep(0.75)
            print('YOU HAVE ONE MORE ATTEMPT!!!!')
            attempt3 = input('PLEASE ENTER VALID PIN:')
            if attempt3 == '1212':
                print('<<<<SUCCESS>>>>')
                break

            else:
                print('INCORRECT PIN ENTERED')
                print('WAIT 2 MINUTES TO TRY AGAIN')
                time.sleep(120)
                print()

yes = 0
valid_option = True
while valid_option == True:
    time.sleep(0.75)
    menu = input('''
>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
Please select an option
        
Welcome to APF INTERNATIONAL BANK.
1 - Display balance
2 - Withdraw Funds
3 - Deposit Funds
4 - print statements
9 - Exit

>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
''')
    print()

    if menu == '1':
         print('Display balance:')
         print('Balance loading >>>>>')
         time.sleep(1)
         print('AVAILABLE BALANCE AS OF', datetime.datetime.now().replace(second=0, microsecond=0), ':PLN ',
               float(user_balance))
         print()
         time.sleep(0.25)

    elif menu == '2':
        print("Withdraw Funds:")
        time.sleep(0.75)
        wf = int(input('''
>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
Enter amount to withdraw:
DENOMINATION:
10:
20:
50:
100:
7 - Other(Must be multiple of 10):
8 - Return to main menu:
9 - Exit:
>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>
'''))
        if wf == user_balance:
            print("Please take your cash: BALANCE:", user_balance)
            user_balance = 0
            never = 'Withdrew', wf


        elif wf > user_balance:
            print('INSUFFICIENT BALANCE')
            never = 0
            yes = yes - 1

        elif wf == 10:
            print('Take your cash: BALANCE:', user_balance - 10, 'PLN')
            user_balance = user_balance - wf
            never = 'Withdrew', wf

        elif wf == 20:
            print('Take your cash: BALANCE:', user_balance - 20, 'PLN')
            user_balance = user_balance - wf
            never = 'Withdrew', wf

        elif wf == 50:
            print('Take your cash: BALANCE:', user_balance - 50, 'PLN')
            user_balance = user_balance - wf
            never = 'Withdrew', wf

        elif wf == 100:
            print('Take your cash: BALANCE:', user_balance - 100, 'PLN')
            user_balance = user_balance - wf
            never = 'Withdrew', wf

        elif wf == 7:
            print('Other Amount')
            oa = int(input('Enter amount to withdraw:'))
            if oa == user_balance and oa % 10 == 0:
                print('Take your cash: BALANCE', user_balance - oa,'PLN')
                user_balance = 0
                never = 'withdrew', oa

            elif oa > user_balance:
                print('INSUFFICIENT BALANCE!!!')
                never = never
                yes = yes - 1

            elif oa % 10 == 0:
                print('Take your cash:', oa,'PLN withdrawn: BALANCE:', user_balance-oa, 'PLN')
                user_balance = user_balance - oa
                never = 'Withdrew', oa

            else:
                print('Invalid amount entered')
                print('Only multiples of 10 allowed')
                never = never
                yes = yes - 1

        elif wf == 8:
            print(menu)
            never = never
            yes = yes - 1

        elif wf == 9:
            time.sleep(1)
            print('Thank you for banking with us')
            sys.exit()

        else:
            print('Invalid input')
            yes = yes - 1

        yes = yes + 1

        if yes > 10:
            trans1 = trans2
            trans2 = trans3
            trans3 = trans4
            trans4 = trans5
            trans5 = trans6
            trans6 = trans7
            trans7 = trans8
            trans8 = trans9
            trans9 = trans10
            trans10 = never

        elif yes == 1:
            trans1 = never

        elif yes == 2:
            trans2 = never

        elif yes == 3:
            trans3 = never

        elif yes == 4:
            trans4 = never

        elif yes == 5:
            trans5 = never

        elif yes == 6:
            trans6 = never

        elif yes == 7:
            trans7 = never

        elif yes == 8:
            trans8 = never

        elif yes == 9:
            trans9 = never

        elif yes == 10:
            trans10 = never

    elif menu == "3":
        print("Deposit funds")
        df = int(input('''
Choose an option:
1 - Deposit
2 - Return to main menu
9 - Return card
'''))

        if df == 1:
            dp = int(input("Enter amount you want to deposit:"))
            if dp > 0:
                print(dp, "PLN deposit confirmed")
                print("AVAILABLE BALANCE:", dp + user_balance, 'PLN')
                user_balance = user_balance + dp
                never = 'Deposited', dp

            elif dp <= 0:
                print("Please enter valid amount:")
                never = never
                yes = yes - 1

        elif df == 2:
            print()
            never = never
            yes = yes - 1

        elif df == 9:
            print("Thank you for banking with us")
            sys.exit()
        yes = yes + 1
        if yes > 10:
            trans1 = trans2
            trans2 = trans3
            trans3 = trans4
            trans4 = trans5
            trans5 = trans6
            trans6 = trans7
            trans7 = trans8
            trans8 = trans9
            trans9 = trans10
            trans10 = never

        elif yes == 1:
            trans1 = never

        elif yes == 2:
            trans2 = never

        elif yes == 3:
            trans3 = never

        elif yes == 4:
            trans4 = never

        elif yes == 5:
            trans5 = never

        elif yes == 6:
            trans6 = never

        elif yes == 7:
            trans7 = never

        elif yes == 8:
            trans8 = never

        elif yes == 9:
            trans9 = never

        elif yes == 10:
            trans10 = never

    elif menu =='4':
        print("Transaction history")
        time.sleep(0.75)
        print()
        print(trans1)
        print(trans2)
        print(trans3)
        print(trans4)
        print(trans5)
        print(trans6)
        print(trans7)
        print(trans8)
        print(trans9)
        print(trans10)

    elif menu =='9':
        print('Thank you for banking with us')
        sys.exit()

    else:
        print("Choose a valid option from menu:")





