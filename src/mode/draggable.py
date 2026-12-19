class Draggable:
    def __init__(self, x, y):
        self.actual_x = x 
        self.actual_y = y 
        self.drop_x = x 
        self.drop_y = y 
        self._is_dragged = False

    def start_drag(self, x, y):
        self._is_dragged = True
    
    def release_drag(self, x, y):
        self._is_dragged = False