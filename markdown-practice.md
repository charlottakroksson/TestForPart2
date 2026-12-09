# The dice example

## What it does

The dice program simulates rolling a dice and adds five values together(hand) to get a total value. 

There are two classes in dice.py 
- `Die` which represents and handle a single die and uses method `roll()` to roll it 
- `Hand` handles the collection of dices and do the calculation for the total value. It uses the method `roll()` to roll it and `total()` to calculate the total value.  

The source code can be found in [dice.py](src/dice/dice.py)
and [__main__.py](src/dice/__main__.py). 

## The code


```python
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```

The constructor in Die takes a random number generator (rng). If we don't pass in one, it creates a new one using random.Random().

This is useful when testing the code because we can use FixedRandom to decide which values we want the dice to return. This way we already know what result to expect and can check if the code works as intended.


## Measurements

## Measurements

| Method | Cyclomatic complexity | Cognitive complexity |
|---|---:|---:|
| `Die.__init__()` | 3 | 2 |
| `Die.roll()` | 1 | 0 |
| `Hand.__init__()` | 3 | 1 |
| `Hand.roll()` | 2 | 0 |
| `Hand.total()` | 3 | 1 |

I used the command `uv run poe metrics` to measure the complexity
of the code. The results show that all methods have low complexity,
which suggests that the code is fairly easy to read and understand.

`Die.__init__()` is overall the most complex method because it
has an if statement and uses `or` to decide which random number
generator to use.




## Test coverage

![Test coverage showing which lines of dice.py are covered by the tests](img/coverage.png)

*Figure 1. Test coverage of dice.py.*

The report shows that we have 100% test coverage in `dice.py`. All 19 statements are covered by the tests, so there are no lines of executable code that haven't been tested.

## Diagrams

### Class diagram

```mermaid
classDiagram
    Hand *-- Die

    class Die {
        +int sides
        -Random _rng
        +int value
        +__init__()
        +roll() int
    }

    class Hand {
        +list dice
        +__init__()
        +roll() list
        +total() int
    }
```
The class diagram shows the two classes and how they are connected. A `Hand` consists of multiple `Die` objects.

### Flowchart

```mermaid
flowchart TD
    A([Start main]) --> B[Create a Hand with five dice]
    B --> C[Roll all dice]
    C --> D[Store the values in a list]
    D --> E[Convert values to a string]
    E --> F[Calculate the total]
    F --> G[Print the values and the total]
    G --> H([End])
```
The flowchart shows what happens when we run the program.
It creates a `Hand` with five dice, rolls them and calculates
the total before printing the result.



