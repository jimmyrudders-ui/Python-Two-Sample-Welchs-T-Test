#SUMMARY - A script that holds functions for python_two_sample_welch's_t-test
#import libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import os
from pathlib import Path
from scipy.stats import gaussian_kde

#gets whether data has title row
def get_title():
    while True:
        title = input("Do your data columns have a title (Yes/No): ").strip().lower()
        if title in ("yes", "no"):
            return title
        else:
            print("Enter 'Yes' or 'No'.")




#read in excel file
def get_df(path, title):
    return pd.read_excel(path, sheet_name=0, header=None)



#load in column from df
def load_column(df, column_num):
    return pd.to_numeric(df.iloc[:, column_num], errors="coerce").dropna().to_numpy()




#name columns if there is a title row
def name_column(df, column_num):
    return df.iat[0, column_num] #name column the title of column (first row of column)





#gets significance level
def get_sig_level():
    while True:
        try:
            sig_level = float(input("Significance Level α (as a decimal): "))
            if 0 < sig_level < 1:
                return sig_level
            else:
                print("Significance level must be between 0 and 1.")
        except ValueError:
            print("Enter a number.")




#gets test type (right: μ0 > μ1, left: μ0 < μ1, two: μ0 ≠ μ1)
def get_test_type(column_0_name, column_1_name):
    print("Types of Test;")
    print(f"\t- Right Tailed Test ---> Alternative Hypothesis: {column_0_name} > {column_1_name}")
    print(f"\t- Left Tailed Test  ---> Alternative Hypothesis: {column_0_name} < {column_1_name}")
    print(f"\t- Two Tailed Test   ---> Alternative Hypothesis: {column_0_name} ≠ {column_1_name}\n")

    while True:
        test_type = input("Test Type (right/left/two): ").strip().lower()
        if test_type in ("right", "left", "two"):
            return test_type
        else:
            print("Enter 'right', 'left', or 'two'.")






#gets file path
def get_file_path():
    while True:
        path = input("Path to Excel file: ").strip().strip('"').strip("'")
        if not os.path.isfile(path):
            print(f"File not found: {path}")
            continue
        if not path.lower().endswith((".xlsx", ".xls")):
            print("Please provide an .xlsx or .xls file.")
            continue

        return path




#Calculates critical t value
def calc_t_critical(df, sig_level, test_type):
    if test_type == "two":
        t_crit = stats.t.ppf(1 - sig_level / 2, df) #divide significance level by two
        return (-t_crit, t_crit) #give both negative and positive t value
    elif test_type == "right":
        return stats.t.ppf(1 - sig_level, df)  #t score with a probability of 1 - significance level
    elif test_type == "left":
        return stats.t.ppf(sig_level, df) #t score with a probability of significance level



#make histograms
def make_hists(column_0, column_1, x_bar_column_0, x_bar_column_1, n_column_0, n_column_1, name_column_0, name_column_1):
    #create plot
    fig, ax = plt.subplots(figsize=(8, 5))

    #combine columns for bin and window calculation
    combined = np.concatenate([column_0, column_1])
    unique = np.unique(combined)

    #decide bins and window
    if len(unique) <= 1: #if all data is constant
        bins = [combined[0] - 0.5, combined[0] + 0.5] #bins
        window = (combined[0] - 1, combined[0] + 1) #window is constant value +- 1
    elif len(unique) <= 10: #if data is discrete, small n
        bins = np.arange(unique.min() - 0.5, unique.max() + 1.5, 1) #integer-centered bins
        window = (bins[0], bins[-1]) #window is smallest and largest value
    else: #continuous or many unique values
        low, high = np.percentile(combined, [1, 99]) #set window as first and 99th percentile

        if low == high: #if percentiles are the same value then window is min and max
            low, high = combined.min(), combined.max()

        bins = int(np.clip(np.sqrt(len(combined)), 8, 30)) #number of bins is between 8 and 30

        window = (low, high)

    #make histograms (same bins and window for both)
    ax.hist(column_0, bins=bins, range=window, density=True, alpha=0.6, edgecolor="white", label=f"{name_column_0} (n = {n_column_0})") # column 0 hist
    ax.hist(column_1, bins=bins, range=window, density=True, alpha=0.6, edgecolor="white", label=f"{name_column_1} (n = {n_column_1})") # column 1 hist

    #make sample mean lines
    ax.axvline(x_bar_column_0, color="blue", lw=2, label=f"{name_column_0} Mean = {x_bar_column_0:.3f}") # column 0 mean line
    ax.axvline(x_bar_column_1, color="orange", lw=2, label=f"{name_column_1} Mean = {x_bar_column_1:.3f}") # column 1 mean line

    #make density lines if number of unique values is 2 or more
    if len(np.unique(column_0)) >= 2:
        kde_col_0 = gaussian_kde(column_0) #get KDE of column
        points_col_0 = np.linspace(window[0], window[1], 200) #make 200 estimated KDE points
        ax.plot(points_col_0, kde_col_0(points_col_0), lw=2, color="midnightblue", label=f"{name_column_0} density") #plot points

    if len(np.unique(column_1)) >= 2:
        kde_col_1 = gaussian_kde(column_1) #get KDE of column
        points_col_1 = np.linspace(window[0], window[1], 200) #make 200 estimated KDE points
        ax.plot(points_col_1, kde_col_1(points_col_1), lw=2, color="tomato", label=f"{name_column_1} density") #plot points

    #set window
    ax.set_xlim(*window)

    ax.set_xlabel("Value")
    ax.set_ylabel("Density")
    ax.set_title(f"Distribution of Sample Data ({name_column_0} vs {name_column_1})")
    ax.legend()

    return fig






#makes t_curve
def make_t_curve(t_score, t_crit, test_type, df, p_value):
    #create plot
    fig, ax = plt.subplots(figsize=(8, 5))

    #make x and y for t curve
    x = np.linspace(-4, 4, 1000)
    y = stats.t.pdf(x, df)
    
    #make t curve
    ax.plot(x, y, color="black", lw=2, label=f"T-distribution (df={df:.3f})")
    
    #shade the rejection region
    if test_type == "two":
        ax.fill_between(x, y, where=(x <= t_crit[0]), color="C3", alpha=0.3, label="Rejection Region")
        ax.fill_between(x, y, where=(x >= t_crit[1]), color="C3", alpha=0.3)
        
    elif test_type == "right":
        ax.fill_between(x, y, where=(x >= t_crit), color="C3", alpha=0.3, label="Rejection Region")
        
    elif test_type == "left":
        ax.fill_between(x, y, where=(x <= t_crit), color="C3", alpha=0.3, label="Rejection Region")

    #shade the p-value region
    if test_type == "two":
        ax.fill_between(x, y, where=(x >= abs(t_score)), color="C0", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")
        ax.fill_between(x, y, where=(x <= -abs(t_score)), color="C0", alpha=0.4)
    elif test_type == "right":
        ax.fill_between(x, y, where=(x >= t_score), color="C0", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")
    elif test_type == "left":
        ax.fill_between(x, y, where=(x <= t_score), color="C0", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")

    #make line for t-score
    t_height = stats.t.pdf(t_score, df)
    ax.vlines(x=t_score, ymin=0, ymax=t_height, color="C0", lw=2.5, label=f"Test Statistic (t = {t_score:.3f})")

    #set x limits
    ax.set_xlim(-5, 5)

    #labels, title, and legend
    ax.set_xlabel("t-value")
    ax.set_ylabel("Density")
    ax.set_title(f"{test_type.capitalize()}-tailed One-Sample t-test")
    ax.legend(loc="upper right", fontsize=9)
    
    return fig





#print results
def print_results(n_column_0, sd_column_0, x_bar_column_0, column_0_name, 
                  n_column_1, sd_column_1, x_bar_column_1, column_1_name, 
                  t_stat, p_value, sig_level):
    print("\n" + "=="*50)
    print("Results of Hypothesis Test")
    print("=="*50)

    #column 0 summary
    print(f"Column Name:        {column_0_name}")
    print(f"Sample Size (n):    {n_column_0}")
    print(f"Sample Mean:        {x_bar_column_0:.3f}")
    print(f"Sample SD:          {sd_column_0:.3f}")

    #column 1 summary
    print(f"\nColumn Name:        {column_1_name}")
    print(f"Sample Size (n):    {n_column_1}")
    print(f"Sample Mean:        {x_bar_column_1:.3f}")
    print(f"Sample SD:          {sd_column_1:.3f}")

    #test summary
    print(f"\nTest Statistic (t): {t_stat:.3f}")
    print(f"P-value:            {p_value:.3f}")

    #conclusion
    if p_value < sig_level:
        print(f"\nDecision: We reject the null hypothesis.")
        print(f"Reason:   p-value ({p_value:.3f}) < alpha ({sig_level})")
    else:
        print(f"\nDecision: We fail to reject the null hypothesis.")
        print(f"Reason:   p-value ({p_value:.3f}) >= alpha ({sig_level})")
    print("=="*50 + "\n")