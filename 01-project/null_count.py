"""
===============================================================================
Function name : null_count
Purpose : Use Python.pandas to count nulls in each column

Variables : fname = user defined filename
            pd_tb = table (from pandas)

Example :
python3 null_count.py filename.csv
===============================================================================
"""
###############################################################################
### Libraries
import sys,csv
import pandas as pd
###############################################################################
### Global variants - if needed
###############################################################################
### Function

def collect_data(fn):
    """
    Collects the data from .csv
    - fn = filename.csv
    """
    dataf = pd.read_csv(fn)
    print(dataf.head(5))
    return dataf

def count_nulls():
    pass

def print_table():
    pass

###############################################################################
### Main

def main():
    fname = sys.argv[1]
    pd_tb = collect_data(fname)

if __name__ == "__main__":
    main()
###############################################################################
