import math

class StatEngine:
    def __init__(self, data):
        self.data = self._clean_data(data)

    def _clean_data(self, data):
        if not data:
            raise ValueError("Data cannot be empty")
        cleaned_data = []
        for item in data:
            if isinstance(item, (int, float)):
                cleaned_data.append(item)
            else:
                raise TypeError(f"Invalid data type: {item}. Elements must be numeric.")
        return cleaned_data

    # Central Tendency
    def get_mean(self):
        return sum(self.data) / len(self.data)

    def get_median(self):
        sorted_data = sorted(self.data)
        n = len(sorted_data)
        mid = n // 2
        if n % 2 == 0:
            return (sorted_data[mid - 1] + sorted_data[mid]) / 2
        else:
            return sorted_data[mid]

    def get_mode(self):
        frequency = {}
        for x in self.data:
            frequency[x] = frequency.get(x, 0) + 1
        max_freq = max(frequency.values())
        if max_freq == 1:
            return "No mode"  # all values are unique
        return [k for k, v in frequency.items() if v == max_freq]

    # Dispersion
    def get_variance(self, is_sample=True):
        n = len(self.data)
        mean = self.get_mean()
        squared_diff = [(x - mean) ** 2 for x in self.data]
        if is_sample:
            if n < 2:
                raise ValueError("Sample variance requires at least 2 data points")
            return sum(squared_diff) / (n - 1)  # Sample Variance
        else:
            return sum(squared_diff) / n  # Population Variance

    def get_standard_deviation(self, is_sample=True):
        return math.sqrt(self.get_variance(is_sample))

    # Outlier Detection
    def get_outliers(self, threshold=2):
        mean = self.get_mean()
        std = self.get_standard_deviation()
        return [x for x in self.data if abs(x - mean) > threshold * std]