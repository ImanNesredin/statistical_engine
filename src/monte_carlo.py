import random

def simulate_crashes(days):
    crashes = 0
    for _ in range(days):
        if random.random() < 0.045:  # 4.5% daily crash probability
            crashes += 1
    return crashes / days