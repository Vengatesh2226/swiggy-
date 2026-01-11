import random

print("welcome to swiggy")
print("hotel names")
print("1.KFC")
print("2.PIZZA HUNT")
hotel = int(input("enter the hotel_number :"))
match hotel:
    case 1:
        print("welcome to KFC")
        print("***menu*** ***price***")
        print("1.leg  '\t' 120")
        print("2.fries  '\t' 90")
        food = int(input("enter the food_number"))

        match food:
            case 1:
                print("the food is leg")
                quant = int(input("enter the qunatity"))
                price = 120

                tot = price * quant
                print("**total amount==", tot)
                print("DO YOU WANT TO PLACE THE ORDER")
                print("1.yes \t  2.NO")
                o = int(input("enter the number"))
                if o == 1:
                    print("order accepted ")
                    print("payment option")
                    print("1.paytm 2.gpay")
                    m = int(input("enter the number"))
                    if m == 1:
                        print("payment on paytm")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    elif m == 2:
                        print("payment on gpay")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        print("enter your otp :")
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    else:
                        print("INVALID PAYMENT OPTION")
                elif o == 2:
                    print("order cancelled")
###########################  kfc food case 2   #####################################################################################
            case 2:
                print("the food is fries")
                quant = int(input("enter the qunatity"))
                price = 90

                tot = price * quant
                print("**total amount==", tot)
                print("DO YOU WANT TO PLACE THE ORDER")
                print("1.yes \t  2.NO")
                o = int(input("enter the number"))
                if o == 1:
                    print("order accepted ")
                    print("payment option")
                    print("1.paytm 2.gpay")
                    m = int(input("enter the number"))
                    if m == 1:
                        print("payment on paytm")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    elif m == 2:
                        print("payment on gpay")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    else:
                        print("INVALID PAYMENT OPTION")
                elif o == 2:
                    print("order cancelled")
       ###############################
    ############################# PIZZA HUNT####################################################

    case 2:
        print("welcome to PIZZA HUNT")
        print("***menu*** ***price***")
        print("1.veg piz  '\t' 150")
        print("2.burger '\t' 100")
        food = int(input("enter the food_number"))

        match food:
            case 1:
                print("the food is veg pizza")
                quant = int(input("enter the qunatity"))
                price = 150

                tot = price * quant
                print("**total amount==", tot)
                print("DO YOU WANT TO PLACE THE ORDER")
                print("1.yes \t  2.NO")
                o = int(input("enter the number"))
                if o == 1:
                    print("order accepted ")
                    print("payment option")
                    print("1.paytm 2.gpay")
                    m = int(input("enter the number"))
                    if m == 1:
                        print("payment on paytm")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    elif m == 2:
                        print("payment on gpay")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        print("enter your otp :")
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    else:
                        print("INVALID PAYMENT OPTION")
                elif o == 2:
                    print("order cancelled")
               ###############################
############################# PIZZA HUNT food case 2####################################################
            case 2:
                print("the food is buger")
                quant = int(input("enter the qunatity"))
                price = 100

                tot = price * quant
                print("**total amount==", tot)
                print("DO YOU WANT TO PLACE THE ORDER")
                print("1.yes \t  2.NO")
                o = int(input("enter the number"))
                if o == 1:
                    print("order accepted ")
                    print("payment option")
                    print("1.paytm 2.gpay")
                    m = int(input("enter the number"))
                    if m == 1:
                        print("payment on paytm")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    elif m == 2:
                        print("payment on gpay")
                        otp = random.randint(1000, 9999)
                        print("your otp is :", otp)
                        usrotp = int(input("enter your otp"))
                        if otp == usrotp:
                            print("the payment is successful, order will arrive soon")
                        else:
                            print("the otp is invalid")
                    else:
                        print("INVALID PAYMENT OPTION")
                elif o == 2:
                    print("order cancelled")