

class Player:
    def __init__(self,color:str,icon:str,bc:str):
        self.color = color
        self.background_color = bc
        self.icon = icon
        self.win_count = 0