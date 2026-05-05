class TennisGame3:
    def __init__(self, player1_name, player2_name):
        self.player1_name = player1_name
        self.player2_name = player2_name
        self.player1 = 0
        self.player2 = 0

    def won_point(self, name):
        if name == self.player1_name:
            self.player1 += 1
        else:
            self.player2 += 1

    def score(self):
        if (self.player1 < 4 and self.player2 < 4) and (
            self.player1 + self.player2 < 6
        ):
            point_name = ["Love", "Fifteen", "Thirty", "Forty"]
            score = point_name[self.player1]
            return (
                score + "-All"
                if (self.player1 == self.player2)
                else score + "-" + point_name[self.player2]
            )
        else:
            if self.player1 == self.player2:
                return "Deuce"
            score = (
                self.player1_name if self.player1 > self.player2 else self.player2_name
            )
            return (
                "Advantage " + score
                if ((self.player1 - self.player2) * (self.player1 - self.player2) == 1)
                else "Win for " + score
            )
