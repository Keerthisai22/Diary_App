def write_note():
    file=open("demo.txt","a")
    notes=input("Enter the notes=")
    file.write(notes+"\n")
    file.close()
    print("Added successfully!")
def read_note():
    file=open("demo.txt","r")
    print("=====================YOUR DIARY=============================")
    print(file.read())
    file.close()
def delete_note():
    file=open("demo.txt","w")
    file.write("")
    print("Deleted Successfully!")
    file.close()
def menu():
    while True:
        print("\n======================== DIARY APP ========================\n")
        print("1.Write Notes")
        print("2.Read Notes")
        print("3.Delete Notes")
        print("4.Exit")
        choice=int(input("Enter the choice="))
        if choice==1:
            write_note()
        elif choice==2:
            read_note()
        elif choice==3:
            delete_note()
        elif choice==4:
            print("Good Bye!")
            break
        else:
            print("Invalid Choice")
menu()
    
    
    
