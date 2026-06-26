
def run_library():
    # Welcome message
    print("Hi,\nWelcome To The Student Library Management System")
    import getpass
    import sys
    sys.path.insert(1,"lib_sys")
    from library import Library
    from student import Student
    from lib_manager import Lib_manager
    # Get manager's name and password
    with open("data\\security\\manager.txt","r") as m:
       manager= m.read()     
    with open("data\\security\\password.txt","r") as p:
      password= p.read()   
    if manager and password:
       manager=manager
       password=password
    else:
      from auth_manager import manager,password
    while True:
       

        # List of variations for "principal" and "student" login options
        prncpl = ['principal', 'principle', 'pricipal', 'prinicipal', 'princpal', 'princiapl', 'pincipal', 'prinicipal', 'prncpl', 'p']  # List of principal variations
        stdnt=['student', 'stduent', 'stduant', 'studnet', 'stduen', 'stdent', 'stutent', 'studdent', 'stduint', 'stuident', 'studant', 'stdnt', 'std', 's']  # List of student variations

        # Prompt the user for the type of login (principal or student)
        login = input("Library Management (Principal) Or Student:\t")

        # Check if the login input matches variations for principal login
        if login.lower() in prncpl:
            # Get name and password input from the principal
            name = input("Enter Your Name:\t")
            passcode = getpass.getpass("Enter Your Password:\t")

            # Create a principal instance of the lib_manager class
            principal = Lib_manager(name)

            # Check if the entered name and password match the manager's credentials
            if name == manager and passcode == password:
                # Prompt for options: Add Books (A) or Check Borrow Details (C)
                options = input("Add Books To Library (A)\n \t OR \nCheck Borrow Details (C)\n \t OR \nChange Password(CP):\t")
                cp= [ "cp","chage password", "changepassword","change pasword","change passwrd","chnage password","cange password","chaange password","chnage passwrod","change passwrd","chage passwrod","change paswurd","change passwod","changee password","chaneg password","chnage passowrd","chnage pasword","chaange passwrd","chaange paswrd","change passwaord","changee pasword"]

                abtl=['add books to library', 'add boook to library', 'add bok to library', 'add bookk to library', 'add book to librari', 'add book to libray', 'add book to librery', 
                        'add book to liberary', 'add book to libraary', 'add book to libarary', 'ad book to library', 'add book too library', 'add book to librry', 'add book to lbirary', 
                        'add book to lirbary', 'add book to libarry', 'add book to libeary',
                        'add book to librar', 'add book to lbirary', 'add book to lirbary', 'add book to lbirary', 'add book to lirbary', 'add book to libray', 'add book to librar',
                            'add book to libeary', 'add book to librery', 'add book to lbirary', 'add book to lirbary', 'add book to lbirary', 'add book to lirbary', 'abtl', 'al', 'a']# List of add books variations
                cbd=['check borrow details', 'chcek borrow details', 'chekc borrow details', 'cehck borrow details', 'check borrarw details', 'check boroww details', 
            'check borro details', 'check borroow details', 'check bororw details', 'check borroe details', 'chekc borrow detaills', 'chcek boroow details', 'check borrow detials', 'check boroow detials', 
            'check borrow detailss', 'check boroow detailss', 'check borrow detaiils', 'check borrow detais', 'check borow detais', 'check boroow detais', 'check borrow deatils', 'check boroow deatils', 'check borrow dteails',
            'check boroow dteails', 'check borrow detalis', 'check boroow detalis', 
            'check borrarw detalils', 'check boroww detalils', 'check borro detalils', 'check borroow detalils', 'cbd', 'c']# List of check borrow details variations

                # Check if the entered option matches variations for checking borrow details
                if options.lower() in cbd:
                    # Call the borrow_details method for the principal instance
                    principal.borrow_details()
                elif options.lower() in abtl:
                    print("\n\tEnter 1 Book At A Time.")
                   # Call the add_books method for the principal instance with the provided list
                    
                    def list():
                        input_list = []
                        while True:
                            item = input(
                                "Enter Name Of The Books To Be Added ( Or Just Click Enter to finish):\t ")
                           
                            if item == "":
                                break
                            input_list.append(item)
                        return input_list
                    principal.add_books(list()) 
                elif options.lower() in cp:
                  from lib_sys.change_password import password
                else:
                    print("Invalid Option.")
            else:
                print("Unautherised Sign In!!!")



        

        elif login.lower() in stdnt:
             # Open and read the booklist.txt file, converting book names to lowercase
            with open("data\\booklist.txt", "r") as f:
               book__list = f.readlines()
               book = [str((book).lower()) for book in book__list]
            # Create an instance of the library class using the book list
            school_library = Library(book)
            # Create a student instance with the student's name and class
            stdname=input("Enter The Name Of The Student:\t")
            try:
               stdclass= int(input("Enter The Class Of The Person:\t"))
            except ValueError :  
                print("Enter Just Number Of Class.") 
                
            if stdclass<=12:
                student1 = Student(stdname,stdclass)
                
                # Prompt the student for options: Check Borrowed Books (C), Borrow Book (B), Return Book (R)
                options = input("Check Your List Of Borrowed Books (C) \n \t OR \nBorrow Book (B) \n \t OR \nReturn Book (R):\t")
                # List of variations for borrowing, returning, and checking borrow details options

                bb=['borrow book', 'borow book', 'boroww book', 'borro book', 'borrwo book', 'bororw book', 'borrw book', 'borrwo bok', 'bororw bok', 'borow bok', 'boroww bok', 'borrow', 'b']         # List of borrow book variations
                rb=['return book', 'retrun book', 'retunr book', 'retrun bok', 'retunr bok', 'reutrn book', 'reutnr book', 'reutrn bok', 'reutnr bok', 'returnn book', 'returnn bok', 'return', 'r']
                # List of return book variations
                cbd=['check borrow details', 'chcek borrow details', 'chekc borrow details', 'cehck borrow details', 'check borrarw details', 'check boroww details', 
        'check borro details', 'check borroow details', 'check bororw details', 'check borroe details', 'chekc borrow detaills', 'chcek boroow details', 'check borrow detials', 'check boroow detials', 
        'check borrow detailss', 'check boroow detailss', 'check borrow detaiils', 'check borrow detais', 'check borow detais', 'check boroow detais', 'check borrow deatils', 'check boroow deatils', 'check borrow dteails',
        'check boroow dteails', 'check borrow detalis', 'check boroow detalis', 
        'check borrarw detalils', 'check boroww detalils', 'check borro detalils', 'check borroow detalils', 'cbd', 'c']# List of check borrow details variations
                
                # Check if the entered option matches variations for checking borrow details
                if options.lower() in cbd:
                    # Call the borrowed_books method for the student instance to display borrowed books
                    student1.borrowed_books()
                # Check if the entered option matches variations for borrowing books
                elif options.lower() in bb:
                    print("\n\tEnter 1 Book At A Time.\n\tAvoid Blank Spaces.")
                    # Display available books using the library's displaybooks method
                    school_library.displaybooks()
                    # Call the borrowbook method for the student instance
                    student1.borrowbook(book)

                # Check if the entered option matches variations for returning books
                elif options.lower() in rb:
                    print("\n\tEnter 1 Book At A Time.\n\tAvoid Blank Spaces.")
                    # Call the returnbook method for the student instance
                    student1.returnbook(book)
                else:
                    print("Invalid Option.")  # Print an error message for an invalid option
            else:
                print("Sorry Invalid Class.")          
        else:
            print("Enter A Valid Option.")  # Print an error message for an invalid login option
if __name__=="__main__": 
  run_library()          
