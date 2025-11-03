with open("mobile_phones.txt","r")as file :

 Mobile = []
 Price = []

 class purchaser :
  def __init__(self) :
         self.name = ""
         self.money = 0

  def choose_name(self) :
        while True :
            name = input("enter your name : ")
            if not name.isdigit() :
                      self.name = name
                      break
            else :
                                  print("please enter your name correctly ")
                                  continue


  def choose_money(self) :
        while True :
            budget = input("enter your budget : ")
            if budget.isdigit() :
                                  self.money = budget
                                  break 
            elif int(budget) < 0 :
                                  print("please enter your budget correctly ")
                                  continue
            else :
                      print("please enter your budget correctly ")
                      continue


 # Read file data first
 for line in file :
     phone_name,price = line.strip().split(",")
     Mobile.append(phone_name)
     Price.append(price)

 class mobile :
  def __init__(self):
     pass

  def display_mobile(self) :
      for i in range(len(Mobile)) :
          print(f"{i+1} - {Mobile[i]}")
  def display_price(self,user_choice) :
      print(f"the price of {Mobile[user_choice-1]} is {Price[user_choice-1]}")

  def display_mobiles_after_buy(self,user_choice) :
      Mobile.pop(user_choice-1)
      Price.pop(user_choice-1)
      self.display_mobile()

class menu :
     def __init__(self) :
       self.name = purchaser().choose_name
       self.real_name = purchaser().name
     def start_menu(self) :
         print(f"hello {self.real_name} to our store")
         desir = input("do you want to buy a mobile ? yes or no ")
         return desir


     def another_mobile_menu(self) :
        pass




class store :
    def __init__(self):
        purchaser1 = purchaser()
        menu1 = menu()
        mobile1 = mobile()


        desir = menu1.start_menu()
        if desir.lower() == "yes" :
             while True :
                mobile1.display_mobile()
                user_choice1 = int(input("enter the number of the mobile do you want to buy"))
                if user_choice1 > len(Mobile) :
                    print("not found try again")
                    continue
                else :
                    print(f"you choosed {Mobile[user_choice1-1]}")
                    continue_or_no =input("do you want to buy it or no : ")
                    mobile1.display_price(user_choice1)
                    if continue_or_no.lower() == "yes" :
                      purchaser1.choose_money() 
                      if purchaser1.money < Price[user_choice1-1] :
                        print("you do not have enought money")
                        low_money = input("do you want to buy another mobile")
                        if low_money.lower() == "yes":
                          continue 
                        else :
                            print("thank you")
                            break
                      else :
                        print("thank you for buying ")
                        mobile1.display_mobiles_after_buy(user_choice1)
                        break


        else :
            print("thanks for visiting our store")

store()


















