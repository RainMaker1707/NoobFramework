from . import Widget
from src import allow_batch, Color
from ctypes import byref
from enum import Enum
import sdl2

class Orientation(Enum):
    HORIZONTAL=0,
    VERTICAL=1,


class WidgetGroup(Widget):
    def __init__(self, group_name: str, x: int = 0, y: int = 0, w: int = 0, h: int = 0, orientation: Orientation = Orientation.VERTICAL, widget_list: list[Widget] = []):
        super().__init__(group_name, x, y, w, h)
        self.orientation: Orientation = orientation
        self.widgets: dict[str, Widget]= {}
        self.add_widget(widget_list)

    @allow_batch
    def add_widget(self, o_widget: Widget, string: str = ""):
        if not string:
            string = o_widget.string()
        if self.widgets.get(string) is not None:
            raise ValueError(f"Widget {string} already present in group {self.string}")
        self.widgets[string] = o_widget