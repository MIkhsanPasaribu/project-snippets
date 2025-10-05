# Financial Data Analysis Snippets Library

## Purpose

This library provides a collection of reusable code snippets for financial data analysis in both Python and R. It offers essential tools for calculating compound interest, generating financial reports, performing statistical analysis, data manipulation, and visualization. These snippets are designed to streamline common financial analysis tasks, enabling analysts and developers to quickly implement robust solutions for processing and analyzing financial data.

---

## Available Snippets

### Python Snippets

Located in `Snippets/Python/`

#### 1. `compund_interest.py`

**Purpose:** Calculates compound interest given principal, annual rate, time period, and compounding frequency.

**Functionality:** Computes the final amount and total interest earned using the compound interest formula: A = P(1 + r/n)^(nt). Includes input validation to ensure non-negative values and positive compounding frequency. Returns both the final amount and interest earned.

**Key Features:**

- Flexible compounding periods (annual, quarterly, monthly, etc.)
- Input validation with error handling
- Returns final amount and total interest

---

#### 2. `finance_report.py`

**Purpose:** Generates a comprehensive financial summary report from time-series price data.

**Functionality:** Accepts parallel lists of dates and closing prices, then calculates key metrics including opening price, closing price, high, low, percent change, and average price. Returns a dictionary containing all summary statistics for quick financial analysis.

**Key Features:**

- Open, close, high, low price tracking
- Percentage change calculation
- Average price computation

---

#### 3. `stats.py`

**Purpose:** Computes basic statistical measures for financial datasets.

**Functionality:** Calculates mean, median, and population standard deviation for a list of numerical values. Uses efficient algorithms for sorting and variance calculation. Essential for understanding data distribution and volatility in financial analysis.

**Key Features:**

- Mean calculation
- Median computation (handles odd/even list lengths)
- Standard deviation (population)

---

### R Snippets

Located in `Snippets/R/`

#### 1. `manipulate_finance_data.R`

**Purpose:** Cleans and enriches financial data frames with date parsing and return calculations.

**Functionality:** Validates data frame structure, converts date strings to Date objects, sorts data chronologically, and calculates simple returns between consecutive prices. Returns an enriched data frame with a new 'Return' column for further analysis.

**Key Features:**

- Date parsing and validation
- Chronological sorting
- Simple return calculation

---

#### 2. `simple_visual.R`

**Purpose:** Creates line plots visualizing price trends over time.

**Functionality:** Generates publication-ready PNG images showing price evolution with date on x-axis and price on y-axis. Automatically sorts data chronologically and validates input structure. Exports plots to specified file paths for reports and presentations.

**Key Features:**

- Automated line plot generation
- Customizable output file path
- Date and price validation

---

#### 3. `summarize_metrics.R`

**Purpose:** Computes comprehensive financial metrics for price vectors or data frames.

**Functionality:** Calculates mean, median, standard deviation, cumulative return, and simple returns. Accepts both numeric vectors and data frames with Price column. Provides complete statistical overview for financial performance analysis and risk assessment.

**Key Features:**

- Multiple input format support
- Comprehensive metric calculations
- Cumulative and simple returns

---

## How to Use the Snippets

### Prerequisites

**Python:**

- Python 3.6 or higher
- No external libraries required (uses standard library only)

**R:**

- R version 3.6 or higher
- No external packages required (uses base R only)

---

### Using Python Snippets

#### Option 1: Import as Module

```python
# Copy the snippet to your project directory
from compund_interest import compund_interest

# Use the function
final_amount, interest = compund_interest(1000, 0.05, 10, 4)
print(f"Final Amount: ${final_amount:.2f}")
print(f"Interest Earned: ${interest:.2f}")
```

#### Option 2: Copy Function Directly

Copy the function definition from any snippet and paste it into your project file.

#### Option 3: Run Standalone

```bash
python Snippets/Python/compund_interest.py
```

---

### Using R Snippets

#### Option 1: Source the File

```r
# Source the snippet into your R environment
source("Snippets/R/manipulate_finance_data.R")

# Use the function
df <- data.frame(
    Date = c("2025-10-05", "2025-10-06", "2025-10-07"),
    Price = c(100.0, 102.5, 105.0)
)
cleaned_df <- clean_financial_data(df)
print(cleaned_df)
```

#### Option 2: Copy Function Directly

Copy the function definition from any snippet and paste it into your R script.

#### Option 3: Run Standalone

```r
# In R console or RStudio
source("Snippets/R/simple_visual.R")
```

---

## Directory Structure

```
project-snippets/
│
├── README.md                           # This file
│
└── Snippets/
    │
    ├── Python/                         # Python snippets
    │   ├── compund_interest.py        # Compound interest calculator
    │   ├── finance_report.py          # Financial summary report generator
    │   └── stats.py                   # Statistical calculations
    │
    └── R/                              # R snippets
        ├── manipulate_finance_data.R  # Data cleaning and enrichment
        ├── simple_visual.R            # Price visualization
        └── summarize_metrics.R        # Financial metrics summary
```

---

## Example Workflows

### Python Workflow: Complete Price Analysis

```python
from stats import mean_median_std
from finance_report import simple_report

# Your price data
dates = ["2025-10-01", "2025-10-02", "2025-10-03", "2025-10-04", "2025-10-05"]
prices = [100.0, 102.5, 101.0, 105.0, 103.5]

# Generate report
report = simple_report(dates, prices)
print("Financial Report:", report)

# Calculate statistics
mean, median, std = mean_median_std(prices)
print(f"Mean: {mean:.2f}, Median: {median:.2f}, Std Dev: {std:.2f}")
```

### R Workflow: Data Processing and Visualization

```r
source("Snippets/R/manipulate_finance_data.R")
source("Snippets/R/simple_visual.R")
source("Snippets/R/summarize_metrics.R")

# Prepare data
df <- data.frame(
    Date = c("2025-10-01", "2025-10-02", "2025-10-03", "2025-10-04", "2025-10-05"),
    Price = c(100.0, 102.5, 101.0, 105.0, 103.5)
)

# Clean and enrich data
cleaned_df <- clean_financial_data(df)

# Generate visualization
create_price_plot(cleaned_df, "my_price_chart.png")

# Calculate metrics
metrics <- summarize_metrics(cleaned_df)
print(metrics)
```

---

## Syntax Validation

All snippets have been validated for:

- **Python**: PEP 8 compliance and Python 3.6+ compatibility
- **R**: R 3.6+ syntax standards

Each snippet includes:

- Input validation and error handling
- Clear function documentation
- Example usage demonstrations
- Type hints (Python) or inline comments (R)

---

## Contributing

To add new snippets:

1. Follow the existing naming conventions
2. Include comprehensive docstrings/comments
3. Add example usage in the `if __name__ == "__main__"` block (Python) or `if (sys.nframe() == 0)` block (R)
4. Keep explanations concise (under 100 words)
5. Ensure code passes basic syntax checks

---

## License

This snippet library is provided as-is for educational and professional use in financial data analysis projects.

---

## Contact

For questions or suggestions, please submit an issue or pull request to the repository.

---

**Last Updated:** October 5, 2025
