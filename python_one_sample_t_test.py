#SUMMARY - A Python script that reads a sample from an Excel file and tests whether its true mean differs from a user-specified 
#          null mean, reporting the test statistic, p-value, confidence interval, and an annotated histogram.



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
from python_one_sample_t_test_functions import get_title, get_file_path, get_df, load_column, name_column

path = get_file_path() #get file path and  whether there is a title
title = get_title()

df = get_df(path, title) #read in excel file and put columns into arrays
column = load_column(df, 0)

if len(column) == 0: #if column is empty abort program
    print("Empty column, ending program.")
    SystemExit

column_name = "Column A"

if title == "yes": #rename columns if there is a title
    column_name = name_column(df, 0)




#get the test_type, null_mean and sig level
from python_one_sample_t_test_functions import get_sig_level, get_test_type, get_null_mean
sig_level = get_sig_level()
test_type = get_test_type()
null_mean = get_null_mean()



#get n, sample mean, and sample sd
x_bar = np.mean(column)
sd = np.std(column, ddof=1)
n = column.size



#get t-score, t critical value, and p-value
from python_one_sample_t_test_functions import calc_t_critical

alt_map = {"right": "greater", "left": "less", "two": "two-sided"} # lt map for test type parameter
result = stats.ttest_1samp(column, popmean=null_mean, alternative=alt_map[test_type]) #calculates t-stat and p value
t_stat = result.statistic
p_value = result.pvalue

t_crit = calc_t_critical(n-1, sig_level, test_type) #calculates critical t-value



#create Sample Distribution Histogram and Save to Outputs Files
from python_one_sample_t_test_functions import make_sample_hist
sample_dist = make_sample_hist(column, null_mean, x_bar, n, column_name)
sample_dist.savefig(OUTPUT_DIR / "sample_distribution.png", dpi=150, bbox_inches="tight")
plt.show()



#make T-Distribution Showing the T-score and associated P value, as well as the t-curve with the t score ploted on it
from python_one_sample_t_test_functions import make_t_curve
t_curve = make_t_curve(t_stat, t_crit, test_type, n - 1, p_value)
t_curve.savefig(OUTPUT_DIR / "t_curve.png", dpi=150, bbox_inches="tight")
plt.show()



#print results
from python_one_sample_t_test_functions import print_results
print_results(n, x_bar, sd, null_mean, t_stat, p_value, sig_level, column_name)