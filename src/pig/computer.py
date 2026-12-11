"""Computer player logic for Pig."""

from pig.game import PigGame


class HoldAt:
    """A strategy for deciding when to hold."""

    def __init__(self, limit: int = 20) -> None:
        self.limit = limit

    def wants_to_roll(self, game: PigGame) -> bool:
        """Decide whether the player should roll again."""
        reached_the_limit = game.turn_total >= self.limit
        holding_wins = game.scores[game.player] + game.turn_total >= game.goal

        return not (reached_the_limit or holding_wins)


def play_turn(game: PigGame, strategy: HoldAt) -> list[int]:
    """Play one turn and return the dice rolls."""
    values = []

    while strategy.wants_to_roll(game):
        value = game.roll()
        values.append(value)

        if value == 1:
            return values

    game.hold()
    return values
