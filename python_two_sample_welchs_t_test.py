#SUMMARY - A Python script that reads a two samples (column A and column B) from an Excel file and tests whether there is a true difference of means,
#          reporting the test statistic, p-value, confidence interval, and an annotated histogram.



#import libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import os
from pathlib import Path
from scipy.stats import gaussian_kde


#Create directory for outputs
SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "Outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)



#get file path, whether there us a title row, read in file, and name columns
from python_two_sample_welchs_t_test_functions import get_title, get_file_path, get_df, load_column, name_column

name_column_0 = "Column A" #set base column names
name_column_1 = "Column B"

path = get_file_path() #get file path and  whether there is a title
title = get_title()

df = get_df(path, title) #read in excel file and put columns into arrays
column_0 = load_column(df, 0)
column_1 = load_column(df, 1)

if len(column_0) == 0 or len(column_0) == 0: #if either column is empty abort program
    print("Empty column, ending program.")
    SystemExit

if title == "yes": #rename columns if there is a title
    column_0_name = name_column(df, 0)
    column_1_name = name_column(df, 1)



#get the alternative hypothesis and sig level
from python_two_sample_welchs_t_test_functions import get_sig_level, get_test_type
sig_level = get_sig_level()
test_type = get_test_type(column_0_name, column_1_name)


#get n, sample mean, and sample sd for column A
x_bar_column_0 = np.mean(column_0)
sd_column_0 = np.std(column_0, ddof=1)
n_column_0 = column_0.size


#get n, sample mean, and sample sd for column B
x_bar_column_1 = np.mean(column_1)
sd_column_1 = np.std(column_1, ddof=1)
n_column_1 = column_1.size


#get t-score and t critical value
from python_two_sample_welchs_t_test_functions import calc_t_critical

alt_map = {"right": "greater", "left": "less", "two": "two-sided"} # alt map for test type parameter
result = stats.ttest_ind(column_0, column_1, alternative=alt_map[test_type], equal_var=False) #calculates t-stat and p value (eqaul_var = false for welchs t-test)
t_stat = result.statistic
p_value = result.pvalue
df = result.df

t_crit = calc_t_critical(df, sig_level, test_type) #calculates critical t-value



#create Sample Distribution Histograms and Save to Outputs Files
from python_two_sample_welchs_t_test_functions import make_hists
sample_dist = make_hists(column_0, column_1, x_bar_column_0, x_bar_column_1, n_column_0, n_column_1, column_0_name, column_1_name)
sample_dist.savefig(OUTPUT_DIR / "sample_distributions.png", dpi=150, bbox_inches="tight")
plt.show()



#make T-Distribution Showing the T-score and associated P value, as well as the t-curve with the t score ploted on it
from python_two_sample_welchs_t_test_functions import make_t_curve
t_curve = make_t_curve(t_stat, t_crit, test_type, df, p_value)
t_curve.savefig(OUTPUT_DIR / "t_curve.png", dpi=150, bbox_inches="tight")
plt.show()



#print results
from python_two_sample_welchs_t_test_functions import print_results
print_results(n_column_0, sd_column_0, x_bar_column_0, name_column_0,
              n_column_1, sd_column_1, x_bar_column_1, name_column_1,
                t_stat, p_value, sig_level)