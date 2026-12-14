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
    Collects the data from .csv and returns it as a dataframe
    - fn = filename.csv
    - dataf = dataframe, result
    """
    dataf = pd.read_csv(fn)
    return dataf

def count_nulls(fn,df):
    """
    Iterates over columns, counts nulls, stores the column names and nulls,
    and returns a new dataframe of null count
    - df = input dataframe
    - cols = list of column names
    - nulls = nro of nuls
    - df_null = dataframe of nulls, result
    """
    all_nulls = df.isna().sum()
    print("==================================================================")
    print("NULL count for : %s"% (fn))
    print("==================================================================")
    print(all_nulls)
    print("==================================================================")

###############################################################################
### Main

def main():
    fname = sys.argv[1]
    pd_tb = collect_data(fname)
    count_nulls(fname,pd_tb)

if __name__ == "__main__":
    main()
###############################################################################
