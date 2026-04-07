from src.stat_engine import StatEngine
from src.monte_carlo import simulate_crashes
import json

def main():
    # Read mock salary data
    with open("data/sample_salaries.json", "r") as file:
        data = json.load(file)

    numbers = data["salaries"]
    stats = StatEngine(numbers)

    print("Mean:", stats.get_mean())
    print("Median:", stats.get_median())
    print("Mode:", stats.get_mode())
    print("Sample Variance:", stats.get_variance(True))
    print("Population Variance:", stats.get_variance(False))
    print("Std Dev:", stats.get_standard_deviation())
    print("Outliers:", stats.get_outliers())

    # Monte Carlo simulation
    for days in [40, 200, 1000]:
        prob = simulate_crashes(days)
        print(f"Days: {days}, Simulated crash probability: {prob}")

if __name__ == "__main__":
    main()