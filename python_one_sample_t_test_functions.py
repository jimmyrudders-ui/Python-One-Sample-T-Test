#SUMMARY - A script that holds functions for python_one_sample_t_test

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
        title = input("Does column A have a title (Yes/No): ").strip().lower()
        if title in ("yes", "no"):
            return title
        else:
            print("Enter 'Yes' or 'No'.")




#gets null mean
def get_null_mean():
    while True:
        try:
            null_mean = float(input("Null Mean: "))
            return null_mean

        except ValueError:
            print("Enter an number.")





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




#gets test type
def get_test_type():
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




#read in excel file
def get_df(path, title):
    return pd.read_excel(path, sheet_name=0, header=None)




#load in column from df
def load_column(df, column_num):
    return pd.to_numeric(df.iloc[:, column_num], errors="coerce").dropna().to_numpy()




#name columns if there is a title row
def name_column(df, column_num):
    return df.iat[0, column_num] #name column the title of column (first row of column)


#Calculates critical t value
def calc_t_critical(df, sig_level, test_type):
    if test_type == "two":
        t_crit = stats.t.ppf(1 - sig_level / 2, df) #divide significance level by two
        return (-t_crit, t_crit) #give both negative and positive t value
    elif test_type == "right":
        return stats.t.ppf(1 - sig_level, df)  #t score with a probability of 1 - significance level
    elif test_type == "left":
        return stats.t.ppf(sig_level, df) #t score with a probability of significance level





#Makes sample_histogram
def make_sample_hist(column, null_mean, sample_mean, n, column_name):
    #create plot
    fig, ax = plt.subplots(figsize=(8, 5)) 


    #decide bins and window
    unique = np.unique(column) #number of unique values in column

    if len(unique) <= 1: #if data is constant
        bins = [column[0] - 0.5, column[0] + 0.5] #bins
        window = (column[0] - 1, column[0] + 1) #window is constant value +- 1
    elif len(unique) <= 10: #if data is discrete, small n
        bins = np.arange(unique.min() - 0.5, unique.max() + 1.5, 1) #bins 9 bins based on smalled and largest values
        window = (bins[0], bins[-1]) # window is smallest and largest value
    else: #if data is discrete, large n
        low, high = np.percentile(column, [1, 99]) #set window as first and 99th percentile

        if low == high: #if first and 99th percentile are the same value then window is min and max
            low, high = column.min(), column.max()

        bins = int(np.clip(np.sqrt(len(column)), 8, 30)) #number of bins is between 8 and 30 

        window = (low, high)

    #make hist
    ax.hist(column, bins=bins, range=window, density=True, alpha=0.6, edgecolor="white", label=f"Sample Data (n = {n})")
    

    #make line for sample and null mean
    ax.axvline(sample_mean, color="k", lw=2, label=f"Sample Mean = {sample_mean:.3f}")
    ax.axvline(null_mean, color="r", lw=2, ls="--", label=f"Null Mean = {null_mean:.3f}")

    #make density lines if number of unique values is 2 or more
    if len(unique) >= 2:
        kde = gaussian_kde(column) #get KDE of column
        points = np.linspace(column.min(), column.max(), 200) #make 200 estimated KDE points
        ax.plot(points, kde(points), lw=2, color = "midnightblue", label=f"{column_name} density") #plot points


    #set window
    ax.set_xlim(*window)

    #make labels, title, and legend
    ax.set_xlabel("Value")
    ax.set_ylabel("Density")
    ax.set_title("Distribution of Sample Data")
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
    ax.plot(x, y, color="k", lw=2, label=f"T-distribution (df={df})")
    
    #shade the rejection region
    if test_type == "two":
        ax.fill_between(x, y, where=(x <= t_crit[0]), color="r", alpha=0.3, label="Rejection Region")
        ax.fill_between(x, y, where=(x >= t_crit[1]), color="r", alpha=0.3)
        
    elif test_type == "right":
        ax.fill_between(x, y, where=(x >= t_crit), color="r", alpha=0.3, label="Rejection Region")
        
    elif test_type == "left":
        ax.fill_between(x, y, where=(x <= t_crit), color="r", alpha=0.3, label="Rejection Region")

    #shade the p-value region
    if test_type == "two":
        ax.fill_between(x, y, where=(x >= abs(t_score)), color="b", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")
        ax.fill_between(x, y, where=(x <= -abs(t_score)), color="b", alpha=0.4)
    elif test_type == "right":
        ax.fill_between(x, y, where=(x >= t_score), color="b", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")
    elif test_type == "left":
        ax.fill_between(x, y, where=(x <= t_score), color="b", alpha=0.4, label=f"Observed P-Value (p = {p_value:.3f})")

    #make line for t-score
    t_height = stats.t.pdf(t_score, df)
    ax.vlines(x=t_score, ymin=0, ymax=t_height, color="r", lw=2.5, label=f"Test Statistic (t = {t_score:.3f})")

    #set x limits
    ax.set_xlim(-5, 5)

    #labels, title, and legend
    ax.set_xlabel("t-value")
    ax.set_ylabel("Density")
    ax.set_title(f"{test_type.capitalize()}-tailed One-Sample t-test")
    ax.legend(loc="upper right", fontsize=9)
    
    return fig





#print results
def print_results(n, sample_mean, sd, null_mean, t_stat, p_value, sig_level, column_name):
    print("\n" + "=="*50)
    print("Results of Hypothesis Test")
    print("=="*50)

    #summary stats
    print(f"Column Name:        {column_name}")
    print(f"Sample Size (n):    {n}")
    print(f"Sample Mean:        {sample_mean:.3f}")
    print(f"Sample SD:          {sd:.3f}")
    print(f"Null Mean:          {null_mean:.3f}")
    print(f"Test Statistic (t): {t_stat:.3f}")
    print(f"P-value:            {p_value:.3f}")

    #conclusion
    if p_value < sig_level:
        print(f"\nDecision: We reject the null hypothesis.")
        print(f"Reason:   p-value ({p_value:.3f}) < alpha ({sig_level})")
    else:
        print(f"\nDecision: We fail to reject the null hypothesis.")
        print(f"Reason:   p-value ({p_value:.3f}) >= alpha ({sig_level})")
        print("=="*50 + "\n")