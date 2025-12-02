from .json import load_json,dump_json
from .function import average,view_table


class Database():

    def __init__(self):
        self.data=load_json()
    
    def new(self,name,age,roll,grade):
        if self.exist(roll):
            raise ValueError("Roll Number shall be unique.")
        self.data[roll]={"name":name,
                         "age":age,
                         "grades":grade,}
        dump_json(self.data)
    
    def update(self,roll,name=None,age=None,grade=None):
        if not self.exist(roll):
            raise ValueError("Roll Number does not exist in database.")
        new_dict={}
        if name is not None:
            new_dict["name"]=name
        if age is not None:
            new_dict["age"]=age
        if grade is not None:
            new_dict["grades"]=grade
        
        self.data[roll].update(new_dict)
        dump_json(self.data)
    
    def delete(self,roll):
        if not self.exist(roll):
            raise ValueError("Roll Number does not exist in database.")
        del self.data[roll]
        dump_json(self.data)
            

    def view_all(self):
        view_table(self.data.items())


    def summery(self):
        report={}
        report["total"]=len(self.data)

        all_ages=[student["age"] for student in self.data.values()]
        if all_ages:
            report["average_age"]=average(all_ages)
            report["youngest"]=min(all_ages)
            report["oldest"]=max(all_ages)
        else:
            report["average_age"]=0.0
            report["youngest"]=None
            report["oldest"]=None
        
        all_grades=[grades for student in self.data.values() for grades in student["grades"]]
        
        if all_grades:
                report["least_marks"]=min(all_grades)
                report["most_marks"]=max(all_grades)
                

        else:
                report["least_marks"]=None
                report["most_marks"]=None

        student_average=[average(student["grades"]) for student in self.data.values()]
        report["average_grade"]=average(student_average) if student_average else 0.0

        return report
    
    def search_roll(self,roll):
        if not self.exist(roll):
            raise ValueError("Roll Number does not exist in database.")
        new_dict={}
        new_dict[roll]=self.data[roll]
        view_table(new_dict.items())

    def search_name(self,name):
        new_dict={}
        for roll,student in self.data.items():
            if name in student["name"]:
                new_dict[roll]=student
        return new_dict
    
    def sort(self,key="roll",reversed=False):
        if key=="roll":
            sorted_list=sorted(self.data.items(),key=lambda item:item[0], reverse=reversed)
        elif key=="average":
            sorted_list=sorted(self.data.items(),key=lambda item:average(item[1]["grades"]), reverse=reversed)
        else:
            sorted_list=sorted(self.data.items(),key=lambda item:item[1][key],reverse=reversed)
        
        view_table(sorted_list)

    def exist(self,roll):
        if roll in self.data:
            return True
        return False