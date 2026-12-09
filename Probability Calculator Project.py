
import copy
import random


class Hat:
    def __init__(self, **kwargs):
        self.contents = []

        for color, count in kwargs.items():
            for i in range(count):
                self.contents.append(color)

    def draw(self, num_balls):
        drawn_balls = []

        if num_balls >= len(self.contents):
            drawn_balls = self.contents.copy()
            self.contents.clear()
            return drawn_balls

        for i in range(num_balls):
            ball = random.choice(self.contents)
            self.contents.remove(ball)
            drawn_balls.append(ball)

        return drawn_balls


def experiment(hat, expected_balls, num_balls_drawn, num_experiments):
    successful_experiments = 0

    for i in range(num_experiments):
        new_hat = copy.deepcopy(hat)

        drawn_balls = new_hat.draw(num_balls_drawn)

        drawn_counts = {}

        for ball in drawn_balls:
            drawn_counts[ball] = drawn_counts.get(ball, 0) + 1

        success = True

        for color, count in expected_balls.items():
            if drawn_counts.get(color, 0) < count:
                success = False
                break

        if success:
            successful_experiments += 1

    return successful_experiments / num_experiments
