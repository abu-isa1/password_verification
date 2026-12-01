password=input("Enter password: ")
isdigit=False
for digit in password:
    if digit.isdigit():
        isdigit=True
has_upper=False
for upper in password:
    if upper.isupper():
        has_upper=True
if len(password) <8:
   print("password is too short")

if not has_upper:
        print("missing uppercase!")
if not isdigit:
       print ("missing digit!") 
if len(password) >=8 and isdigit and has_upper :
    print ("Password is valid ! ✅")
