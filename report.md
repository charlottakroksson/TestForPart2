# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Charlotta Kroksson*
- **Email:** *charlotta.kroksson0020@stud.hkr.com*
- **Education program:** *Bachelor Programme in Software Development*
- **Group in Assignment 2:** *11, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

<!--
Replace this comment with one to three paragraphs: what makes code easy or hard to read, test and change, in your
own words, from the code you have met so far.

Written at the end of exercise 03, before the course has said much about clean code, and committed then. Do not
change the text afterwards: chapter 11 compares with it, and the commit shows when it was written.
-->
To me, clean code is code that is easy to read, understand, test and debug. I think you should be able to look at someone else's code and get an idea of what it does without being an total expert in programming.

From previous assignments, I have noticed how much of a difference clear names and a good structure can make, especially when trying to find an error. I also think it is important to be able to go back to your own code after some time and still understand what you have written. Another thing I find important is having a good code structure that makes it easier to change one part of the program without affecting the rest

## 2 The project and its tools

<!--
How a Python project is set up in the course, and the tools that keep it in order: uv, poe, ruff, pytest, coverage.
Which helped you, which got in your way, and which would you keep in your next project?
-->

- Learned how to use `uv` to run Python programs and tests.
- Learned how to use `poe` to run different tasks.
- Learned how to use `ruff` to check and format code.
- Learned how to create and read a test coverage report.
- Learned more about Markdown, such as adding tables, images
  and diagrams.

### What I did

### An open question

### What I think now

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->


### What I did

- I created a test list before writing the unit tests for the game of Pig.
- I used a fixture to create a new game for each test.
- I used FakeDie to control the dice rolls.
- I used parametrization to test different values without repeating code.
- I used `pytest.raises()` to test error handling.

I reached 100% line and branch coverage in `game.py`.

![Coverage results](img/pig-coverage.png)

*100% coverage before fixing the bug.*

Even though the coverage was 100%, the test `test_a_score_exactly_at_the_goal_wins` failed when the player reached exactly 20 points.

![Failed test](img/pig-failed-test.png)

*The failed test.*

I fixed the bug by changing `>` to `>=` in the `hold()` method. This allows the player to win when the score is equal to or higher than the goal.

![Code change](img/pig-code-change.png)

*The change in game.py.*

After fixing the bug, I ran all the Pig tests again and all 27 tests passed.

![Passed tests](img/pig-passed-tests.png)

*Test results after fixing the bug.*

### An open question

- How do I know when I have written enough tests if 100% coverage does not guarantee that the code is correct?

### What I think now

- Writing a test list before writing the tests helped me understand what needed to be tested.
- Fixtures and parametrization make it easier to write tests without repeating code.
- I learned that 100% coverage does not mean that the code is free from bugs. It is also important to test different situations and boundary values.
- Unit tests make it easier to change the code and check that existing functionality still works.

## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

In this exercise, I worked with the Red-Green-Refactor cycle. I started by writing a failing test, marked it with `xfail` and made a commit. I then wrote the code needed to make the test pass, removed the `xfail` mark and made a new commit. I also refactored the code to improve readability without changing its behaviour.

**Evidence from my Git history:**

- `09323f6` – Red: HoldAt rolls when the turn total is 0
- `29b271c` – Green: HoldAt rolls when the turn total is 0

### An open question

How much should I think about the implementation before writing the first test?

### What I think now

I found this exercise more difficult than Exercise 04 (Unit Testing). I thought it would be easier because I already had a list of what to test. However, I found it difficult to know how much each test should cover. It felt a bit backwards because I often started thinking about how to make the test pass before I had even written the failing test.

I also felt that I lost some of my creativity because I was focusing more on following the TDD process than on exploring different ways to write the code. This might be because I am not used to working this way yet.

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
