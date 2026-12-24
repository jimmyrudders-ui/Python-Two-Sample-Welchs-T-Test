## Two Sample Welches t-Test from Excel
A Python project that reads two samples of numeric data from an Excel file (columns A and B) and performs a two-sample Welch's t-test to determine whether there is a true difference of means. It reports the sample statistics, the test statistic, the p-value, and a decision, and it generates two annotated plots: a histogram of both samples and a t-distribution curve showing the rejection region and the observed p-value.

## Features
- Interactive command-line prompts (no need to edit the code)
- Reads the first two columns of the first sheet of an .xlsx / .xls file
- Optional header row handling
- Supports right-tailed, left-tailed, and two-tailed tests
- Computes sample size, sample mean, sample standard deviation, t-statistic, p-value, and critical t-value for each group
- Uses Welch's t-test (does not assume equal variances)
- Saves two annotated figures to an Outputs/ folder:
  - sample_distributions.png - histograms of both samples with means marked
  - t_curve.png - t-distribution with rejection region and observed p-value shaded
- Prints a clear decision and the reason for it


## Requirements
- Python 3.8+
- matplotlib
- numpy
- pandas
- scipy
- openpyxl
- pandas 

## Installation
git clone https://github.com/jimmyrudders-ui/Python-Two-Sample-Welchs-T-Test.git
cd Python-Two-Sample-Welchs-T-Test
pip install matplotlib numpy pandas scipy openpyxl