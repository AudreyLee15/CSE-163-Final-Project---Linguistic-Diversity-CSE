# The World We Speak In: Linguistic Diversity throughout US-American Generations 

This project was made for CSE 163 at the Univeristy of Washington, and was developed using JupyterLab.

## Overview

"The World We Speak In" (TWWSI) is was designed as a data visualization and analysis tool to better understand language demographics
throughout the United States. Its primary purpose is the combination and comparison between two surveys from the United States census bureau from 2024:
B16004 and c16001. The former is focused on the age groups of spoken languages, while the latter is broader in its categorization of languages.

## Using the program

### Dependencies and Installation

TWWSI is ran in Python, and for both 'bar_plots.py' and 'scatter_plots.py' it requires the following libraries:
* pandas
* seaborn
* matplotlib.pyplot

To run the program, it requires the following datasets:
* Language Spoken At Home.csv
* Age by Language Spoken.csv
Both datasets can be retrieved at https://data.census.gov/table/ACSDT1Y2024.B16004?q=B16004 and https://data.census.gov/table?q=c16001 respectively.

### Running

Once the pairs of python files and datasets are installed, the code is ready to run:

```
python bar_plots.py
```
&

```
python scatter_plots.py
```

For each program that's ran, there will be two plots named '(plot type)_plot1.png' and '(plot type)_plot2.png'.

## Authors

* Audrey Lee
* Skylar Webster
