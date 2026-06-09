import random
a = 0
b = 0
items = ["бумага" , "камень" , "ножницы"]
c_choice = random.choice(items)
n = input("ваш предмет:")
def main(n , c_choice , items  , a , b):
    while a or b != 3:
        if c_choice == "бумага":
          if n == "камень":
            print("Ответ компьютера:" , c_choice)
            b = b + 1
            print("computer won!")
            print("computer score:" , b)
          if n == "ножницы":
            print("Ответ компьютера:" , c_choice)
            a = a + 1
            print("you won! , + 1 point")
            print("your score:" , a)
          if n == c_choice:
            print("Ответ компьютера:" , c_choice)
            print("draw")
        if c_choice == "камень":
          if n == "бумага":
            print("Ответ компьютера:" , c_choice)
            a = a + 1
            print("you won! , + 1 point")
            print("your score:" , a)
          if n == "ножницы":
            b = b + 1
            print("Ответ компьютера:" , c_choice)
            print("computer won!")
            print("computer score:" , b)
          if n == c_choice:
            print("draw")
        if c_choice == "ножницы":
          if n == "бумага":
            b = b + 1
            print("Ответ компьютера:" , c_choice)
            print("computer won!")
            print("computer score:" , b)
          if n == "камень":
            a = a + 1
            print("Ответ компьютера:" , c_choice)
            print("you won!  , + 1 point")
            print("your score:" , a)
          if n == c_choice:
            print("Ответ компьютера:" , c_choice)
            print("draw")
        if a or b != 3:
          n = input("ваш предмет:")
          c_choice = random.choice(items)
        if a == 3:
          print("YOU WON 3 TIMES!")
          break
        if b == 3:
          print("COMPUTER WON 3 TIMES!")
          break
        
        
    
main(n , c_choice , items , a ,b)

