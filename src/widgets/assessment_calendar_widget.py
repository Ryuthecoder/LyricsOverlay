from PyQt6.QtCore import Qt, QRect
from PyQt6.QtGui import QColor
from core.widget import Widget

class AssessmentCalendarWidget(Widget):

    def __init__(self, widget_id: str, always_on_top: False):
        super().__init__(widget_id, always_on_top)
        self.assessments = assessments 
        self.days_shown = days_shown
        self.message = str
        self.engine = engine 
        self.login = edsby_login

    def start(self):
        pass
    def stop(self):
        pass

    def load_state(self, state: dict):
        pass

    def show_assessments(self, assessments: list<Assessments>):
        pass

    def show_message(self, text, str)
        pass

    def draw_content(self, painter)

    