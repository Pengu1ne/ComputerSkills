# Finding trends and anomalies form the data

The idea of this exercise is to:

1. Convert .csv into SQL dataset
2. Find trends and anomalies
3. BONUS: visualize data

The data is taken from [UK Police open data](https://data.police.uk/data/).
The exercise is started by taking only 2026-09 and Avon and Somerset Constabulary.

## Progress

1. Downloaded - :green_circle:
2. Translated into SQL - :green_circle:
    - NULL handling - :yellow_circle:
        - Dates: dates were in 'YYYY-MM' format and changed into 'YYYY-MM-DD', where 'DD' = 01 :green_circle:
        - Counted NULLs by SQL QUERY (AI assisted) - :green_circle:
        - Counted NULLs by Python/pandas - :green_circle:
        - Replace longitude/latitude by averages. Resason: data from one street - :yellow_circle:
        - Replace last_outcome as "Unknown". Reason: not known - :yellow_circle:
        - Replace context as "Unknown". Reason: not known - :yellow_circle:
        - Rest: leave NULLs. Reason: official data and should be updated as such. - :yellow_circle: / :green_circle:
3. Add a new table and modify it the same way :red_circle:
    - Visualise trends (Power BI)  :red:circles:
    - Create a ML script to predict trends (Python) :red_circle:
