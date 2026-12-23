## One-Sample t-Test from Excel
A Python project that reads a sample of numeric data from an Excel file (column A) and performs a one-sample t-test against a user-specified null mean. It then reports the sample statistics, the test statistic, the p-value, and a decision, and it generates two annotated plots: a histogram of the sample and a t-distribution curve showing the rejection region and the observed p-value.

## Features
- Interactive command-line prompts (no need to edit the code)
- Reads the first column of the first sheet of an `.xlsx` / `.xls` file
- Optional header row handling
- Supports right-tailed, left-tailed, and two-tailed tests
- Computes sample size, sample mean, sample standard deviation, t-statistic, p-value, and critical t-value
- Saves two annotated figures to an `Outputs/` folder:
  - `sample_distribution.png` — histogram with sample mean and null mean marked
  - `t_curve.png` — t-distribution with rejection region and observed p-value shaded
- Prints a clear decision and the reason for it

## Requirements
- Python 3.8+
- [matplotlib](https://matplotlib.org/)
- [numpy](https://numpy.org/)
- [pandas](https://pandas.pydata.org/)
- [scipy](https://scipy.org/)
- [openpyxl](https://openpyxl.readthedocs.io/) (needed by pandas to read `.xlsx` files)

## Installation
git clone https://github.com/jimmyrudders-ui/Python-One-Sample-T-Test.git
cd Python-One-Sample-T-Test
pip install matplotlib numpy pandas scipy openpyxl