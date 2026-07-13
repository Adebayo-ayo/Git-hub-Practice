


def add(a,b):
  answer=a+b
  print(str(a)+str("+")+str(b)+str("=")+str(answer))

def sub(a,b):
  answer=a-b
  print(str(a)+str("-")+str(b)+str("=")+str(answer))

def mul(a,b):
  answer=a*b
  print(str(a)+str("*")+str(b)+str("=")+str(answer))

def div(a,b):
  if b==0:
    print("ZeroDivisionError!")
  else:
     answer=a/b
  print(str(a)+str("/")+str(b)+str("=")+str(answer))


def exp(a,b):
  answer=a**b
  print(str(a)+str("**")+str(b)+str("=")+str(answer))

while True:
    print("\nA. Addition")
    print("B. Subtraction")
    print("C. Multiplication")
    print("D. Division")
    print("E. Exponential")
    print("F.exit")

    choice=input("Enter your choice: It happens all the time songs zucchini so")
    if choice == "a" or choice == "A":
      print("Addition")
      a=int(input("input first number✍️ "))
      b=int(input("input second number✍️  "))
      add (a,b)
    elif  choice =="b" or choice == "B":
      print("Subtraction")
      a=int(input("input first number✍️ "))
      b=int(input("input second number✍️ "))
      sub (a,b) 
    elif choice =="c" or choice == "C":
      print("Multiplcation")
      a=int(input("input first number "))
      b=int(input("input second number  "))
      mul (a,b) 

    elif choice =="d" or choice == "D":
      print("Division")
      a=int(input("input first number "))
      b=int(input("input second number  "))
      div (a,b)

    elif choice =="e" or choice == "E":
      print("Exponential")
      a=int(input("input first number "))
      b=int(input("input second number  "))
      exp (a,b) 

    elif choice == "f" or choice == "F":
      print("stop")
      break
    else:
      print("invalid choice! Please Try again.")
while True:
    print('\n\n Enter the first Alphabet of the item purchased to check the price')

    item=input("Enter the name of the item:  ")
    if item=="QU" or item=="qu":
        print("See You Next Time, Goodbye ✌️!")
        break
    elif item=="A" or item=="a":
            print(" An Apple #1500")

    elif item=="B" or item=="b":
             print("#1500")

    elif item=="C" or item=="c":
            print("#1500")

    elif item=="D" or item=="d":
            print("#1500")

    elif item=="E" or item=="e":
        print("#1500")

    elif item=="F" or item=="f":
        print("#1500")

    elif item=="G" or item=="g":
        print("#1500")

    elif item=="H" or item=="h":
        print("#1500")

    elif item=="I" or item=="i":
        print("#1500")

    elif item=="J" or item=="j":
        print("#1500")

    elif item=="K" or item=="k":
        print("#1500")

    elif item=="L" or item=="l" :
        print("#1500")

    elif item=="M" or item=="m" :
        print("#1500")

    elif item=="N" or item=="n" :
        print("#1500")

    elif item=="O" or item=="o" :
        print("#1500")

    elif item=="P" or item=="p" :
        print("#1500")

    elif item=="Q" or item=="q" :
        print("#1500")

    elif item=="R" or item=="r" :
        print("#1500")

    else:
        print(f"Please enter the first letter from (A-R)")

import image3 as image
import qrcode
def generate_qrcode(text):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=12,
        border=4,
    )

    qr.add_data(text)
    qr.make(fit=True)
    qr.make_image(png=True)

    img = qr.make_image(fill_color="red", back_color="white",)
#  img = qr.add_data(middle_image=img)
    img.save("QR@.png")

generate_qrcode(input("Enter QR Code: "))








