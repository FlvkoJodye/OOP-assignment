class Player:

  def __init__(self, player_name, player_position):
    self.player_name = player_name
    self.player_position = player_position


class NFLTeam:

  def __init__(self, team_name, player_list):
    self.team_name = team_name
    self.player_list = player_list

  def display_team(self):
    print(f"Team Name: {self.team_name}")
    print("Players:")
    for player in self.player_list:
      print(f"- {player.player_name} ({player.player_position})")


player1 = Player("Joe Montana", "QB")
player2 = Player("Barry Sanders", "RB")
player3 = Player("Jerry Rice", "WR")
player4 = Player("Graham Gano", "K")

player_list = [player1, player2, player3, player4]

my_team = NFLTeam("Flvko's Team", player_list)

my_team.display_team()