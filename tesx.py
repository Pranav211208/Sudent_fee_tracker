data=[]
def add_student():
    while True:
        uid=int(input("uid:"))
        name=input("enter your name:")
        sclass=int(input("enter class:"))
        fees=int(input("enter your fees:"))
        fepaid=int(input("fees paid:"))
        student=[uid,name,sclass,fees,fepaid]
        data.append(student)
        choice=input("want to add more record(y/n):")
        if choice in 'Nn':
            break
    print("student data added succesfully")
def all_student_data():
    print("all studnet data:")
    for i in data:
        print(i)
def fees_paid():
    for i in data:
        if len(i)==5:
            if i[3]==i[4]:     
                i.append('fees paid')
            else:
                i.append('fees npaid')
    print('student data marked succesfully')
def unpaid_student():
    print('student with unpaid fees')
    for i in data:
        if i[3]!=i[4]:
            print("unpaid student data")
            print(i)
def search():
    id=int(input('enter uid of student which to be search:'))
    found=False
    for i in data:
        if i[0]==id:
            print('student with this uid:')
            print(i)
            found=True
            break
    if not found:
        print("student with this uid doesn't exist")
def menu():
    while True:
        ch=int(input("what you want \nAdd student record(1):\nDisplay all stdent record(2):\nMark fees paid or not(3):\nDisplay student data whoes fees is unpaid(4):\nSearch student(5):\nWant to exit(6):"))
        if ch==1:
            add_student()
        elif ch==2:
            all_student_data()
        elif ch==3:
            fees_paid()
        elif ch==4:
            unpaid_student()
        elif ch==5:
            search()
        elif ch==6:
            break
        else:
            print("wrong input")
menu()

        
         





