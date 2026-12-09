# Test list

# New game
# [X] The first player starts.
# [ ] All scores start at zero.
# [ ] The turn total starts at zero.
# [ ] A new game is not over.
# [ ] The default goal is 100.

# Roll
# [ ] A roll returns the value of the die.
# [X] A roll from 2 to 6 adds to the turn total.
# [X] Multiple rolls add up during a turn.
# [X] A roll of 1 resets the turn total and ends the turn.

# Hold
# [X] Holding adds the turn total to the score.
# [ ] Holding resets the turn total.
# [ ] Holding ends the turn.
# [X] Holding without rolling passes the turn.
# [X] The turn goes back to the first player.

# Winning
# [X] Reaching the goal wins the game.
# [ ] The game is over when a player wins.
# [X] Rolling after the game is over is not allowed.
# [X] Holding after the game is over is not allowed.

# Invalid games and edge cases
# [X] A game with no players is not allowed.
# [X] A game with one player is not allowed.
# [X] Players must have different names.
# [X] A goal of 0 is not allowed.
# [x] A goal of 1 is allowed.

"""Tests for pig.game."""

import pytest

from pig.game import PigGame


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    game = PigGame(["Ada", "Bo"])

    assert game.goal == 100


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value, fake_die):
    game.die = fake_die(value)

    game.roll()

    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),  # many small rolls
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total, fake_die):
    game.die = fake_die(*rolls)

    for _ in rolls:
        game.roll()

    assert game.turn_total == turn_total


def test_a_1_loses_the_turn_total_and_passes_the_turn(game, fake_die):
    game.die = fake_die(5, 1)
    game.roll()

    game.roll()

    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game, fake_die):
    game.die = fake_die(5)
    game.roll()

    game.hold()

    assert game.scores["Ada"] == 5


def test_a_hold_without_any_roll_passes_the_turn(game):
    game.hold()

    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    players = []
    for i in range(count):
        players.append(f"Player {i + 1}")
    game = PigGame(players)

    for _ in players:
        game.hold()

    assert game.player == players[0]


def test_pig_needs_at_least_two_players():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame(["Ada"])


def test_pig_needs_at_least_two_players_also_with_none():
    with pytest.raises(ValueError, match="at least 2 players"):
        PigGame([])


def test_the_players_need_different_names():
    with pytest.raises(ValueError, match="different names"):
        PigGame(["Ada", "Ada"])


def test_the_goal_must_be_at_least_1():
    with pytest.raises(ValueError, match="at least 1"):
        PigGame(["Ada", "Bo"], goal=0)


def test_a_goal_of_1_is_allowed():
    game = PigGame(["Ada", "Bo"], goal=1)

    assert game.goal == 1


def test_no_roll_after_the_game_is_over(game, fake_die):
    game.die = fake_die(6, 6, 6, 6)
    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game, fake_die):
    game.die = fake_die(6, 6, 6, 6)
    for _ in range(4):
        game.roll()
    game.hold()

    with pytest.raises(RuntimeError, match="the game is over"):
        game.hold()


def test_a_score_exactly_at_the_goal_wins(game, fake_die):
    game.die = fake_die(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    game.hold()

    assert game.winner == "Ada"
