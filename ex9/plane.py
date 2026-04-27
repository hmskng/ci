def nthPerson(n: int):
     if n==1:
         return 1
     else:
         return 0.5
while True:
    print("1)input\n2)exit")
    choice=int(input("Enter the choice:"))
    if choice==1:
        n=int(input("Enter the nth person no:"))
        print(nthPerson(n))
    else:
        break
