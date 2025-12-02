from utils.database import Database
import utils.function as func



def main():
    print(f"{func.INFO}Welcome To Student Management System")
    db = Database()
    while True:
        code=func.Menu()
        match code:
            case 1:
                print(f"{func.INFO}Please Provide detail to add new student in database")
                print(f"{func.ERROR}[WARNING]: Roll number must be unique.")
                roll=func.roll()
                if db.exist(roll):
                    print(f"{func.ERROR}[WARNING]: The given roll no. already exists in Database.")
                    print(f"{func.INFO}If You want to update it, please choose option 4.")
                else:
                    db.new(func.name(),func.age(),roll,func.grades())
                    print(f"{func.SUCCESS}[SUCCESS]: New student added to database.")
                func.wait()
            case 2:
                print(f"{func.INFO}The Table is:")
                db.view_all()
                func.wait()
            
            case 3:
                print(f"{func.INFO}You Want to search for students:")
                search_code=func.search()
                if search_code==1:
                    roll=func.roll()
                    if db.exist(roll):
                        print(f"--- Exact Match Found (Roll: {roll}) ---")
                        db.search_roll(roll)
                    else:
                        print(f"{func.ERROR}[WARNING]: {roll} roll no. does not exist in database")
                        print(f"{func.INFO}Please enter correct roll no.")
                elif search_code==2:
                    name=func.name()
                    new_dict=db.search_name(name)
                    if new_dict:
                        print(f"--- Found {len(new_dict)} Partial Name Match(es) ---")
                        func.view_table(new_dict.items())
                    else:
                        print(f"{func.ERROR}[WARNING]: {name} name does not exist in database")
                        print(f"{func.INFO}Please enter correct name.")
                elif search_code==3:
                    print(f"{func.WARNING}User choose to terminate the operation.")
                func.wait()


            case 4:
                print(f"{func.INFO}You want to update the database:")
                roll=func.roll()
                if db.exist(roll):
                    print(f"{func.INFO}The previous data is: ")
                    db.search_roll(roll=roll)
                    update_code=func.update()
                    match update_code:
                        case 1:
                            db.update(roll,func.name(),func.age(),func.grades())
                        case 2:
                            db.update(roll,name=func.name())
                        case 3:
                            db.update(roll,age=func.age())
                        case 4:
                            db.update(roll,grade=func.grades())
                        case 5:
                            print(f"{func.WARNING}User choose to terminate the operation.")
                    if update_code!=5:
                         print(f"{func.SUCCESS}[SUCCESS]: Data updated")
                else:
                    print(f"{func.ERROR}[WARNING]: {roll} does not exist in database.")
                    print(f"{func.INFO}Please enter correct roll no.")
                    print(f"{func.INFO}If you want to create a new entry, please choose option 1.")
                func.wait()
            
            case 5:
                print(f"{func.INFO}You Want to Delete an item from database.")
                roll=func.roll()
                if db.exist(roll):
                    db.search_roll(roll)
                    delete=input(f"{func.ERROR}[WARNING]: ARE YOU SURE YOU WANT TO DELETE{roll}.THIS ACTION IS IRREVERSIBLE.(Y/N): \n").strip().lower()
                    if delete=="y":
                        db.delete(roll)
                        print(f"{func.SUCCESS}[SUCCESS]: Data has been deleted.")
                    else:
                        print(f"{func.WARNING}Operation cancelled by user.")
                func.wait()
            
            case 6:
                print(f"{func.INFO}You Would like to sort the data.")
                sort_code=func.sort()
                reverse=func.reversed()
                match sort_code:
                    case 1:
                        print(f"{func.INFO}Sorting by Roll Number")
                        db.sort(key="roll",reversed=reverse)
                    case 2:
                        print(f"{func.INFO}Sorting by Name")
                        db.sort(key="name",reversed=reverse)
                    case 3:
                        print(f"{func.INFO}Sorting by Average Grades")
                        db.sort(key="average",reversed=reverse)
                    case 4:
                        print(f"{func.INFO}Sorting by Age")
                        db.sort(key="age",reversed=reverse)
                    case 5:
                        print(f"{func.WARNING}Operation cancelled by user.")
                func.wait()
            
            case 7:
                print(f"{func.INFO}The Summery Report of the data is:")
                data=db.summery()
                print(f"{func.TABLE}| {"METRIC":<20} | {"VALUE":<20} |")
                for metric,value in data.items():
                    print(f"{func.TABLE}{"-"*46}")
                    print(f"{func.TABLE}| {(metric.replace("_"," ")).upper():<20} | {value:<20} |")
                func.wait()
            case 8:
                print(f"{func.OTHER}Exiting...")
                break
    

if __name__=="__main__":
    main()