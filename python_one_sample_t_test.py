#SUMMARY - A Python script that reads a sample from an Excel file and tests whether its true mean differs from a user-specified 
#          null mean, reporting the test statistic, p-value, confidence interval, and an annotated histogram.



#import libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
import os
from pathlib import Path


#Create directory for outputs
SCRIPT_DIR = Path(__file__).resolve().parent
OUTPUT_DIR = SCRIPT_DIR / "Outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


#get whether there us a title, the null hypothesis, confidence level, and whether it is a right, 
#left, or two sided test
from python_one_sample_t_test_functions import get_title, get_null_mean, get_sig_level, get_test_type, get_file_path
path = get_file_path()
title = get_title()
null_mean = get_null_mean()
sig_level = get_sig_level()
test_type = get_test_type()

#read in column A until empty
from python_one_sample_t_test_functions import load_sheet
sheet = load_sheet(path, title)



#get n, sample mean, and sample sd
sample_mean = np.mean(sheet)
sample_sd = np.std(sheet, ddof=1)
n = sheet.size



#get t-score and t critical value
from python_one_sample_t_test_functions import calc_t_critical
alt_map = {"right": "greater", "left": "less", "two": "two-sided"}
result = stats.ttest_1samp(sheet, popmean=null_mean, alternative=alt_map[test_type])
t_stat = result.statistic
p_value = result.pvalue
t_crit = calc_t_critical(n-1, sig_level, test_type)



#create Sample Distribution Histogram and Save to Outputs Files
from python_one_sample_t_test_functions import make_sample_hist
sample_dist = make_sample_hist(sheet, null_mean, sample_mean, n)
sample_dist.savefig(OUTPUT_DIR / "sample_distribution.png", dpi=150, bbox_inches="tight")
plt.show()



#make T-Distribution Showing the T-score and associated P value, as well as the t-curve with the t score ploted on it
from python_one_sample_t_test_functions import make_t_curve
t_curve = make_t_curve(t_stat, t_crit, test_type, n - 1, p_value)
t_curve.savefig(OUTPUT_DIR / "t_curve.png", dpi=150, bbox_inches="tight")
plt.show()



#print results
from python_one_sample_t_test_functions import print_results
print_results(n, sample_mean, null_mean, t_stat, p_value, sig_level)