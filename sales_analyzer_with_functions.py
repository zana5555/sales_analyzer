week_days =["saturday", "sunday", "monday", "tuesday", "wednesday", "thursday", "friday"]
days = {}
def get_valid_day():
    while True:
            day = input("which day do you want to input? " \
            "saturday,sunday,monday,tuesday,wednesday,thursday,friday :")
            day = day.strip().lower()
            if day in week_days and day not in days.keys():            
                return day
            else: 
                print("you have not eneterd a day name or you have entered a day twice !")
                continue

def get_valid_sale():
     while True:
                try:
                    sale_of_day = float(input("please enter this day's sale quantity : "))
                    if sale_of_day >=0:
                        return sale_of_day
                except ValueError:
                    continue
def valid_answer():
     while True:
        answer = input("have you finished ? y/n :").strip().lower()
        if answer == "y" or answer == "n":
            return answer
        else:
            continue
days.update([(get_valid_day(),get_valid_sale())])
while True:

     if valid_answer() =="y":
          break
     else:
         days.update([(get_valid_day(),get_valid_sale())])
         continue

total = sum(days.values())
average_sales = total/len(days)
print(f"total sales = {total} and average of sales = {average_sales}")
          
