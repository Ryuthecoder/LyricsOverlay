from dataclasses import dataclass
from datetime import date

@dataclass
class Assessment: 
    title: str 
    course: str 
    due: date 

    def days_left(self):
        return (self.due - date.today()).days