from dataclasses import dataclass
from datetime import date

@dataclass
class Assessment: 
    title: str 
    course: str 
    date: date 

    def days_left(self):
        return (self.due - date.today()).days