import random

class Field:
  def __init__(self, field, row, column, cell):
    self.field = field
    self.row = row
    self.column = column
    self.cell = cell

  def create_field(self):
    for i in range(self.row):
      self.field.append([])
      for j in range(self.column):
        self.field[i].append('[_]')

  def show(self):
    for i in range(self.row):
      for j in range(self.column):
        print(self.field[i][j], ' ', end='')  
      print('')

class User:
  def __init__(self, user_skin, field, stats):
    self.user_skin = user_skin
    self.field = field
    self.user_x = None
    self.user_y = None
    self.stats = stats

  def user_move_choice(self):
    while True: 
      try:
        self.user_x = int(input('Please enter x coodinate of your move from 1 to 3:'))
        if not 1 <= self.user_x <= 3:
          raise ValueError
      except ValueError: 
        print('Enter a number 1-3.')
      else:
        self.user_x = self.user_x - 1
      break

    while True: 
      try:
        self.user_y = int(input('Please enter x coodinate of your move from 1 to 3:'))
        if not 1 <= self.user_y <= 3:
          raise ValueError
      except ValueError: 
        print('Enter a number 1-3.')
      else:
        self.user_y = self.user_y - 1
      break


  def user_move(self):
    self.field[self.user_x][self.user_y] = self.user_skin
    self.stats.record_move()
    

class Bot:
  def __init__(self, bot_skin, field, stats):
    self.bot_skin = bot_skin
    self.field = field
    self.bot_x = None
    self.bot_y = None
    self.stats = stats

  def bot_choice(self):
    while True:
      self.bot_x = random.randint(0,2)
      self.bot_y = random.randint(0,2)
      if self.field[self.bot_x][self.bot_y] == '[_]':
            self.field[self.bot_x][self.bot_y] = self.bot_skin
            self.stats.record_move()
            break

  def bot_move(self):
    self.field[self.bot_x][self.bot_y] = self.bot_skin
    return self.field[self.bot_x][self.bot_y]

class Winner:
  def __init__(self, field, bot_skin, user_skin):
    self.bot_skin = bot_skin
    self.field = field
    self.user_skin = user_skin
    
  def winner(self):
        options = {
                    'r1': [self.field[0][0], self.field[0][1], self.field[0][2]],
                    'r2': [self.field[1][0], self.field[1][1], self.field[1][2]],
                    'r3': [self.field[2][0], self.field[2][1], self.field[2][2]],
                    'c1': [self.field[0][0], self.field[1][0], self.field[2][0]],
                    'c2': [self.field[0][1], self.field[1][1], self.field[2][1]],
                    'c3': [self.field[0][2], self.field[1][2], self.field[2][2]],
                    'd1': [self.field[0][0], self.field[1][1], self.field[2][2]],
                    'd2': [self.field[0][2], self.field[1][1], self.field[2][0]]
                }
        for i in options:
            row = options[i]
            if row == [self.bot_skin] * 3:
                print('Bot wins')
                return True
            elif row == [self.user_skin] * 3:
                print('User wins')
                return True

        for row in self.field:
            for i in row:
                if i == "[_]":
                 return False

        print("It's a tie!")
        return True

class Statistics:
  def __init__(self):
      self.move_count = 0
      self.winner = None

  def record_move(self):
      self.move_count += 1

  def set_winner(self, winner_name):
      self.winner = winner_name

  def show(self):
      print(f"Total moves: {self.move_count}")
      if self.winner:
          print(f"Winner: {self.winner}")
      else:
          print("It's a tie!")

    
def validate(item):
  if not item.isdigit():
      print('Enter a number')
      return None
  item = int(item)
  if not 1 <= item <= 3:
      print('Enter a number between 1 and 3')
      return None
  return item

def play_game():
  game_field = Field([], 3, 3, '[_]')
  game_field.create_field()
  stats = Statistics()

  user = User('[X]', game_field.field, stats)
  bot = Bot('[O]', game_field.field, stats)
  winner_check = Winner(game_field.field, bot.bot_skin, user.user_skin)

  while True:
      game_field.show()
      user.user_move_choice()
      user.user_move()
      result = winner_check.winner()
      if result:
          stats.set_winner(result)
          break

      bot.bot_choice()
      bot.bot_move()
      result = winner_check.winner()
      if result:
          stats.set_winner(result)
          break

  game_field.show()
  stats.show()

play_game()
