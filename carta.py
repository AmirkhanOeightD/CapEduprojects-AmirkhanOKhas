from time import*
import random , threading
name = input("Введите имя пользователя:")

while True:
    password = input("Введите пароль:")
    a = len(password)
    if a < 5:
        print("пароль принят")
        break
    else:
        print("пароль должен быть меньше 5 символов!")
       
print("вы зарегистрировались! , теперь войдите в свой акк")

while True:
    name_in = input("Введите имя пользователя:")
    if name_in != name:
        print("неверное имя пользователя!")

    else:
        print("имя пользователя найдено , теперь введите пароль")
        break
while True:          
    password_in = input("Введите пароль:")
    if password_in != password:
        print("неверный пароль!")
    else:
        print("вы вошли!")
        break       
kartochki = []
otvety = []
s = 0
print("теперь вы можете добавлять карточки для повторения!")
kartochka1 = input("Введите вопрос в карточку:")
kartochki.append(kartochka1)
otvet1 = input("Введите ответ на этот вопрос:")
otvety.append(otvet1)
kartochka2 = input("Введите вопрос в карточку:")
kartochki.append(kartochka2)
otvet2 = input("Введите ответ на этот вопрос:")
otvety.append(otvet2)
kartochka3 = input("Введите вопрос в карточку:")
kartochki.append(kartochka3)
otvet3 = input("Введите ответ на этот вопрос:")
otvety.append(otvet3)
print("""
отлично! переходим к повторению ,
сейчас выйдет любая ваша карточка
и вы должны на нее ответить в течении 30 секунд правильно!
      """)
a = random.choice(kartochki)
print("Первый вопрос:" , a)
index1 = kartochki.index(a)

otvetnavopros = input("Введите ответ:")
if otvetnavopros == otvety[index1]:
    print("Верно! +1 балл")
    s = s + 1
else:
    print("неверно , следующий вопрос!")
kartochki.pop(index1)
b = random.choice(kartochki)
print("Второй вопрос:" , b)
index2 = kartochki.index(b)
otvetnavopros2 = input("Введите ответ:")
if otvetnavopros2 == otvety[index2]:
    print("Верно! + 1 балл")
    s = s + 1
else:
    print("неверно , следующий вопрос!")
kartochki.pop(index2)
c = random.choice(kartochki)
print("Третий вопрос:" , c)
index3 = kartochki.index(c)
otvetnavopros3 = input("Введите ответ:")
if otvetnavopros3 == otvety[index3]:
    print("Верно! + 1 балл")
    s = s + 1
else:
    print("неверно , следующий вопрос!")
kartochki.pop(index3)
print("викторина окончена ! ваши очки:" , s)




