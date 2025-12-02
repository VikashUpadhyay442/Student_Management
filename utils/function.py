from colorama import Fore,init
init(autoreset=True)

SUCCESS=Fore.GREEN
ERROR=Fore.RED
OTHER=Fore.BLUE
INFO=Fore.CYAN
PROMPT=Fore.MAGENTA
TABLE=Fore.YELLOW
WARNING=Fore.YELLOW

W_ROLL=15
W_NAME=30
W_AGE=5
W_GRADES=35
W_AVERAGE=10



command="""Code of commands are: 
1. Add Student
2. View All Student
3. Search Student
4. Update Student
5. Delete Student
6. Sort Student
7. Summery Report
8. Exit"""

def Menu():
    while True:
        print(f"{INFO}{command}")
        try:
            code=int(input(f"{PROMPT}What would you like to do: ").strip())
            if not 0<code<9:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter correct Code.")
            wait()
        else:
            return code

update_code="""Code of commands are:
1. Update All
2. Update Name
3. Update Age
4. Update Grades
5. Exit"""

def update():
    while True:
        print(f"{INFO}{update_code}")
        try:
            code=int(input(f"{PROMPT}What would You like to update: ").strip())
            if not 0<code<6:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter correct Code.")
        else:
            return code

search_code="""Code of commands are:
1. Search By Roll No.
2. Search By Name(be it incomplete)
3. Exit"""

def search():
    while True:
        print(f"{INFO}{search_code}")
        try:
            code=int(input(f"{PROMPT}How would You like to search: ").strip())
            if not 0<code<4:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter correct Code.")
            wait()
        else:
            return code

sort_code="""Code of commands are:
1. Sort By Roll No.
2. Sort By Name
3. Sort By Average Grades
4. Sort By Age
5. Exit"""

def sort():
    while True:
        print(f"{INFO}{sort_code}")
        try:
            code=int(input(f"{PROMPT}How would You like to sort the data: ").strip())
            if not 0<code<6:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter correct Code.")
            wait()
        else:
            return code

def reversed():
    while True:
            try:
                direction=input(f"{PROMPT}Would you like it in ascending or descending form.(A/D): ").strip().lower()
                if direction=="a":
                    return False
                elif direction=="d":
                    return True
                else:
                    raise ValueError
            except ValueError:
                print(f"{ERROR}[WARNING]: Please enter correct option.")
                wait()
            else:
                return direction
                

def name():
    while True:
        try:
            name=input(f"{PROMPT}Please enter Name:\n").strip().title()
            if (not (name.replace(" ","")).isalpha()) or len(name)<1:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter correct name.")
        else:
            return name

def age():
    while True:
        try:
            age=int(input(f"{PROMPT}Please enter age in years:\n").strip())
            if age<=0:
                raise ValueError
        
        except ValueError:
            print(f"{ERROR}[WARNING]: Please enter a positive number.")
        else:
            return age

def roll():
    while True:
        try:
            roll=input(f"{PROMPT}Please enter Roll Number:\n").strip()
            if len(roll)<1 or not roll.isalnum():
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please Enter correct Roll Number.")
        else:
            return roll

def grades():
    while True:
        try:
            grade_input=input(f"{PROMPT}Enter grades separated by commas:\n").strip().split(",")
            grade=[int(x) for x in grade_input]
            if len(grade)<1:
                raise ValueError
        except ValueError:
            print(f"{ERROR}[WARNING]: Please Enter correct grades.")
        else:
            return grade

def average(total):
        valid_number=[]
        for i in total:
            try:
                valid_number.append(float(i))
            except (ValueError,TypeError):
                print(f"{ERROR}[WARNING]: Skipping {i} because it is not a number.")
                continue
        if not valid_number:
            return 0.00
        
        return f"{sum(valid_number)/len(valid_number):.2f}"

def view_table(data):
        print(f"{TABLE}| {"ROLL NO.":<{W_ROLL}} | {"NAME":<{W_NAME}} | {"AGE":<{W_AGE}} | {"GRADES":<{W_GRADES}} | {"AVERAGE":<{W_AVERAGE}} |")
        for roll,student in data:
            print(f"{TABLE}{"-"*(W_AVERAGE+W_AGE+W_GRADES+W_NAME+W_ROLL+16)}")
            print(f"{TABLE}| {roll:<{W_ROLL}} | {student['name']:<{W_NAME}} | {student['age']:<{W_AGE}} | {str(student['grades']):<{W_GRADES}} | {average(student['grades']):<{W_AVERAGE}} |")

def wait():
   input(f"{OTHER}Press Enter key to continue...")