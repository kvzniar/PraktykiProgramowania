class TennisGame2:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name

        # zmiana nazwy
        self.player1_points = 0
        self.player2_points = 0

    def won_point(self, player_name):
        # hardcode nazw
        if player_name == self.player1_name:
            self.p1_score()
        elif player_name == self.player2_name:
            self.p2_score()
        else:
            raise ValueError("Unknown player name")

    def score(self):
        result = ""
        player1_result = ""
        player2_result = ""

        # remis  wjeden blok
        if self.player1_points == self.player2_points:
            if self.player1_points < 3:
                result = self._point_name(self.player1_points) + "-All"
            else:
                result = "Deuce"

        # uproszczenuie wyniku
        elif self.player1_points < 4 and self.player2_points < 4:
            player1_result = self._point_name(self.player1_points)
            player2_result = self._point_name(self.player2_points)
            result = player1_result + "-" + player2_result

        # przeniesienie logiki przewagi i wygranej do osobnej funkcji
        else:
            result = self._advantage_or_win()

        return result

    def _point_name(self, points):
        # usunięcie wielu powtarzających się ifów
        if points == 0:
            return "Love"
        if points == 1:
            return "Fifteen"
        if points == 2:
            return "Thirty"
        return "Forty"

    def _advantage_or_win(self):
        # roznica punktow - uproszczenie konca
        point_difference = self.player1_points - self.player2_points

        if point_difference == 1:
            return "Advantage " + self.player1_name
        if point_difference == -1:
            return "Advantage " + self.player2_name
        if point_difference >= 2:
            return "Win for " + self.player1_name
        return "Win for " + self.player2_name

    def p1_score(self):
        self.player1_points += 1

    def p2_score(self):
        self.player2_points += 1
