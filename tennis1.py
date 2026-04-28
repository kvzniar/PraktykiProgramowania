class TennisGame1:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        if player_name == self.player1_name:
            self.player1_points += 1
        elif player_name == self.player2_name:
            self.player2_points += 1


    def score(self):
        result = ""
        temp_score = 0

        # remis
        if self.player1_points == self.player2_points:
            result = {
                0: "Love-All",
                1: "Fifteen-All",
                2: "Thirty-All",
            }.get(self.player1_points, "Deuce")

        # przewaga / wygrana
        elif self.player1_points >= 4 or self.player2_points >= 4:
            result = self._endgame_score()

        # normalny wynik
        else:
            for i in range(1, 3):
                if i == 1:
                    temp_score = self.player1_points
                else:
                    result += "-"
                    temp_score = self.player2_points

                result += {
                    0: "Love",
                    1: "Fifteen",
                    2: "Thirty",
                    3: "Forty",
                }[temp_score]

        return result

    def _endgame_score(self):
        point_difference = self.player1_points - self.player2_points

        if point_difference == 1:
            return f"Advantage {self.player1_name}"
        if point_difference == -1:
            return f"Advantage {self.player2_name}"
        if point_difference >= 2:
            return f"Win for {self.player1_name}"
        return f"Win for {self.player2_name}"