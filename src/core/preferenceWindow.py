from core.settings_store import _instance 
from core.widget_manager import WidgetManager


class PreferenceWindow:

    def __init__(self, manager: WidgetManager):
        self.manager = manager 
    