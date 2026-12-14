# Finding trends and anomalies form the data

The idea of this exercise is to:

1. Convert .csv into SQL dataset
2. Find trends and anomalies
3. BONUS: visualize data

The data is taken from [UK Police open data](https://data.police.uk/data/).
The exercise is started by taking only 2026-09 and Avon and Somerset Constabulary.

## Progress

1. Downloaded - DONE
2. Translated into SQL - WIP
    - NULL handling - WIP
        - Dates: dates were in 'YYYY-MM' format and changed into 'YYYY-MM-DD', where 'DD' = 01
        - Counted NULLs by SQL QUERY (AI assisted) - DONE
        - Counted NULLs by Python/pandas - DONE
        - Replace longitude/latitude by averages. Resason: data from one street - WIP
        - Replace last_outcome as "Unknown". Reason: not known - WIP
        - Replace context as "Unknown". Reason: not known - WIP
        - Rest: leave NULLs. Reason: official data and should be updated as such. - WIP/DONE
