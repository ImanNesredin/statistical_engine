# Statistical Engine & Monte Carlo Simulation

## Project Overview
This project implements a **pure-Python statistical engine** from scratch and uses it to analyze numerical data and simulate probabilistic scenarios. It demonstrates statistical concepts like **mean, median, mode, variance, standard deviation, and outlier detection**, and applies the **Law of Large Numbers** through a Monte Carlo simulation of server crashes.

---

## Folder Structure

statistical_engine/

│

├── data/

│ └── sample_salaries.json # Mock dataset of 50 startup salaries

├── src/

│ ├── init.py

│ ├── stat_engine.py # Contains StatEngine class

│ └── monte_carlo.py # Monte Carlo server simulation

├── tests/

│ ├── init.py

│ └── test_stat_engine.py # unittest suite for StatEngine

├── README.md

└── main.py # Entry point to run analysis and simulations


---

## Mathematical Logic
### Variance
- **Sample Variance (Bessel’s correction):**  
\[
s^2 = \frac{\sum (x_i - \bar{x})^2}{n-1}
\]  
- **Population Variance:**  
\[
\sigma^2 = \frac{\sum (x_i - \bar{x})^2}{n}
\]  

### Median
- If the dataset has an **odd number** of elements, the median is the middle value.  
- If the dataset has an **even number**, the median is the average of the two middle values.  

### Mode
- Returns all values that appear most frequently.  
- If all values are unique, returns `"No mode"`.

---

## Setup Instructions
1. Clone the repository:
```bash
git clone https://github.com/ImanNesredin/statistical_engine.git
cd statistical_engine
python main.py
