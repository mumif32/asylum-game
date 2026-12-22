class Enemy:
  def __init__(self, x, y):
    self.x = x
    self.y = y
    self.radius = 12
    
  def update(self, dt, player):
    pass
    
  def touches(self, player):
    return False
