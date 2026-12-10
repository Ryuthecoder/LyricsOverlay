from PyQt6.QtCore import QObject, QTimer, pyqtSignal
from services.calendar_service import fetch_feed, parse_assessments



class AssessmentEngine (QObject):

    _instance = None #priv attribute 
    updated = pyqtSignal(list)
    failed = pyqtSignal(str)

    @classmethod #like the static method in java
    def instance(cls):
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance 


    updated = pyqtSignal(list)
    failed = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.feeds = {}
        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)

    def set_feeds(self, feeds:dict):
        self.feeds = feeds
    def start(self):
        self.refresh()
        self.timer.start(30*60*1000)

    def stop(self):
        self.timer.stop()

    def refresh(self):
        if not self.feeds:
            self.failed.emit("add edsby links in settings.json")
            return

        assessments = []
        for course, url in self.feeds.items():
            try:
                ics_text = fetch_feed(url)
                assessments += parse_assessments(ics_text, course)
            except Exception:
                self.failed.emit(f"could not load {course}")
                return
            
        assessments.sort(key=lambda assessment: assessment.due)
        self.updated.emit(assessments)
            
        

