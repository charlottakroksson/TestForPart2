"""Tests for pig.computer: a computer player for Pig, built test first."""

# Test list

# HoldAt
# [X] 1. HoldAt(20) rolls when the turn total is 0
# [X] 2. HoldAt(20) holds when the turn total is 20
# [X] 3. HoldAt(20) rolls at 19 and holds at 25
# [X] 4. The limit is 20 by default
# [X] 5. HoldAt(10) holds at 10
# [X] 6. Holds below the limit when holding wins the game
# [X] 7. Rolls when holding is one short of winning

# play_turn
# [X] 8. Rolls until the strategy holds, then holds
# [X] 9. Stops on a 1
# [X] 10. Returns the values it rolled
# [X] 11. Can win the game
# [X] 12. Two computer players play a whole game to the end

import pytest

from pig.computer import HoldAt, play_turn
from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with the default goal of 100."""
    return PigGame(["Ada", "Bo"])


def test_hold_at_20_rolls_when_the_turn_total_is_0(game):
    strategy = HoldAt(20)

    assert strategy.wants_to_roll(game)


def test_hold_at_20_holds_when_the_turn_total_is_20(game):
    strategy = HoldAt(20)
    game.turn_total = 20

    assert not strategy.wants_to_roll(game)


@pytest.mark.parametrize(
    "turn_total, expected",
    [
        (19, True),
        (25, False),
    ],
)
def test_hold_at_20_below_and_above_limit(game, turn_total, expected):
    strategy = HoldAt(20)
    game.turn_total = turn_total

    assert strategy.wants_to_roll(game) == expected


def test_hold_at_has_default_limit_of_20():
    strategy = HoldAt()

    assert strategy.limit == 20


def test_hold_at_10_holds_when_the_turn_total_is_10(game):
    strategy = HoldAt(10)
    game.turn_total = 10

    assert not strategy.wants_to_roll(game)


def test_hold_at_holds_when_holding_wins_the_game(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 5

    assert not strategy.wants_to_roll(game)


def test_hold_at_rolls_when_one_short_of_winning(game):
    strategy = HoldAt(20)
    game.scores[game.player] = 95
    game.turn_total = 4

    assert strategy.wants_to_roll(game)


def test_play_turn_rolls_until_the_strategy_holds(game, fake_die):
    strategy = HoldAt(20)
    game.die = fake_die(6, 6, 6, 4)

    play_turn(game, strategy)

    assert game.scores["Ada"] == 22
    assert game.player == "Bo"


def test_play_turn_stops_when_rolling_a_one(game, fake_die):
    strategy = HoldAt(20)
    game.die = fake_die(5, 1)

    play_turn(game, strategy)

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


def test_play_turn_returns_the_values_rolled(game, fake_die):
    strategy = HoldAt(20)
    game.die = fake_die(6, 6, 6, 4)

    values = play_turn(game, strategy)

    assert values == [6, 6, 6, 4]


def test_play_turn_can_win_the_game(game, fake_die):
    strategy = HoldAt(20)
    game.scores["Ada"] = 95
    game.die = fake_die(6)

    play_turn(game, strategy)

    assert game.is_over()
    assert game.winner == "Ada"


def test_a_game_between_two_computer_players_ends():
    game = PigGame(["Ada", "Bo"])
    players = {"Ada": HoldAt(20), "Bo": HoldAt(25)}

    while not game.is_over():
        play_turn(game, players[game.player])

    assert game.scores[game.winner] >= 100
