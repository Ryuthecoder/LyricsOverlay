from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import QColor
from core.widget import Widget
from services.assessment_engine import AssessmentEngine

class AssessmentCalendarWidget(Widget):

    def __init__(self, widget_id: str, always_on_top: bool = False):
        super().__init__(widget_id, always_on_top)
        self.assessments = [] 
        self.days_shown = 14
        self.message = "Yet to be loaded"
        self.engine = AssessmentEngine()
        self.engine.updated.connect(self.show_assessments)
        self.engine.failed.connect(self.show_message)

    def start(self):
        self.engine.start()
    def stop(self):
        self.engine.stop()
    

    def load_state(self, state: dict):
        super().load_state(state)
        self.days_shown = state.get("days_shown", 14)
        self.engine.set_feeds(state.get("feeds",{}))
        

    def show_assessments(self, assessments: list):
        self.assessments = []
        for assessment in assessments:
            if assessment.days_left() <= self.days_shown:
                self.assessments.append(assessment)

        self.message =""
        if not self.assessments:
            self.message = f"Nothing due in {self.days_shown} days"
        self.update()


    def show_message(self, text: str):
        self.message = text
        self.update()

    def draw_content(self, painter):
        painter.setPen(QColor("white"))


        if self.message:
            painter.drawText(30,40,self.message)
            return

        y=40
        for assessment in self.assessments:
            painter.drawText(30, y, f"{assessment.days_left()}d {assessment.title} ({assessment.course})")
            y += 20