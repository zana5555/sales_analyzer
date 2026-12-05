""" this code get the sale quantity of any day of the week and
returns the totall sales of the days and the average sales """
week_days =["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
days = {}
while True:
    while True:
        day = input("which day do you want to input? " \
        "saturday,sunday,monday,tuesday,wednesday,thursday,friday :")
        day = day.strip().lower()
        if day in week_days and day not in days.keys():            
            break
        else: 
            print("you have not eneterd a day name or you have entered a day twice !")
            continue

    while True:
            try:
                sale_of_day = float(input("please enter this day's sale quantity : "))
                if sale_of_day >=0:
                    break
            except ValueError:
                continue
    days.update([(day,sale_of_day)])
    while True:
         answer = input(" have you finished ? ,y/n :").strip().lower()
         if answer == "y":
            total = sum(days.values())
            average_sales = total/len(days)
            print(f"total sales = {total} and average of sales = {average_sales}")
            break

         elif answer == "n":
             break
         else:
             print("only enter y or n")
             continue
    
    if answer == "n":
        continue
    else: 
        break
    

            
             

    