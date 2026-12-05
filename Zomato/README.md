# Zomato Data Analysis & Exploratory Data Analysis (EDA)

## Project Overview

This project explores a Zomato restaurant dataset using Python. The goal
is to understand restaurant distribution, customer ratings, average
pricing, delivery times, cuisine preferences, and relationships between
these variables.

The analysis follows the main stages of Exploratory Data Analysis (EDA):
data understanding, data cleaning, univariate analysis, bivariate
analysis, multivariate analysis, missing-value handling, and outlier
detection.

## Objectives

-   Understand the structure and characteristics of the dataset.
-   Explore restaurant distribution across locations.
-   Analyse restaurant ratings, average prices, and delivery times.
-   Identify popular cuisines and frequently occurring restaurant names.
-   Explore relationships between ratings, prices, delivery times,
    cuisines, and locations.
-   Handle missing values and inspect potential outliers.

## Tools and Libraries

-   **Python**
-   **Pandas** --- data manipulation and analysis
-   **NumPy** --- numerical operations and conditional transformations
-   **Matplotlib** --- data visualisation
-   **Seaborn** --- statistical visualisation

## Dataset

The project uses `zomato_dataset.csv`.

The analysis focuses on columns including:

-   `Location`
-   `Rating`
-   `Average Price`
-   `Average Delivery Time`
-   `Cuisine`
-   `Restaurant Name`
-   `Safety Measure`

Some columns initially contain text or mixed-format values. For example,
ratings and prices require conversion to numeric formats, while the
delivery-time column contains both delivery durations and status
messages.

> Make sure `zomato_dataset.csv` is available in the same directory as
> the notebook, or update the file path in the notebook.

## Project Workflow

### 1. Data Understanding and Cleaning

-   Inspected the dataset structure, dimensions, column names, and data
    types.
-   Removed a record with a missing location.
-   Converted the rating column into a numeric format, representing
    `"New"` as `0`.
-   Cleaned the average price column by removing non-numeric characters
    and converting it to numeric.
-   Extracted delivery durations from the mixed-format delivery-time
    column.
-   Split multi-cuisine entries to analyse individual cuisines.

### 2. Univariate Analysis

Explored individual variables to understand their distributions and
frequencies:

-   Restaurant distribution by location.
-   Rating distribution.
-   Average restaurant pricing.
-   Delivery-time distribution.
-   Cuisine frequency.
-   Frequency of restaurant names.

### 3. Bivariate Analysis

Explored relationships between pairs of variables, including:

-   Rating vs Location
-   Rating vs Average Price
-   Rating vs Restaurant Name
-   Rating vs Delivery Minutes
-   Rating vs Cuisine
-   Average Price vs Location
-   Average Price vs Cuisine
-   Average Price vs Delivery Minutes
-   Location vs Delivery Minutes

### 4. Multivariate Analysis

Examined multiple variables together using correlation analysis,
heatmaps, and scatter plots.

The analysis included:

-   Average Price, Delivery Minutes, and Rating.
-   Average Price, Rating, and Location.

### 5. Missing-Value Handling

-   Dropped records with missing cuisine and average-price values
    because their proportions were very small.
-   Used hierarchical median imputation for missing ratings:
    restaurant-wise, followed by cuisine-wise and location-wise medians.
-   Extracted available delivery durations and handled missing delivery
    times using restaurant-wise and then location-wise medians.

**Note:** Imputed values are estimates and should not be interpreted as
original observed values.

### 6. Outlier Detection

Used the Interquartile Range (IQR) method to identify potential outliers
in numerical columns, including:

-   Average Price
-   Delivery Minutes
-   Rating

Potential outliers were inspected and retained where they could
represent genuine differences between restaurants. An IQR outlier is not
automatically an incorrect data point.

## Key Findings

-   Kolkata has the highest number of restaurants in the dataset,
    followed by Kanpur.
-   A rating of 4 is the most common.
-   Delhi NCR has the highest average rating among the locations
    discussed in the analysis, at approximately 4.09.
-   Most restaurants have average prices between ₹10 and ₹170.
-   Average delivery time is approximately 33 minutes, with many
    restaurants falling in the 20--40 minute range.
-   North Indian is the most frequently listed cuisine, followed by Fast
    Food.
-   Goan cuisine has an average listed price of approximately ₹280 among
    cuisines with at least 35 observations.
-   Baskin Robbins and Grameen Kulfi are among the most frequently
    occurring restaurant names.
-   Average price and rating show almost no correlation in the analysis.
-   Rating and delivery time do not show a meaningful linear
    relationship.
-   Shimla has one of the highest average restaurant prices
    (approximately ₹334), while Junagadh has a lower average
    (approximately ₹121).
-   Bhavnagar has the lowest average delivery time (approximately 20
    minutes), while Motihari has the highest (approximately 51 minutes).

These findings are descriptive and reflect the dataset analysed. They
should not be interpreted as proof of causation.

## Repository Structure

``` text
Zomato-EDA/
│
├── Zomato.ipynb
├── zomato_dataset.csv
└── README.md
```

The filenames above are suggested; adjust them to match the files in
your repository.

## How to Run

1.  Clone or download this repository.

2.  Make sure Python is installed.

3.  Install the required libraries:

    ``` bash
    pip install pandas numpy matplotlib seaborn jupyter
    ```

4.  Place `zomato_dataset.csv` in the expected location.

5.  Open the notebook:

    ``` bash
    jupyter notebook
    ```

6.  Run the cells in `Zomato.ipynb` from top to bottom.

## Conclusion

This project provided hands-on practice with data cleaning, exploratory
analysis, visualisation, missing-value treatment, and outlier detection.
It helped identify patterns in restaurant locations, pricing, cuisines,
ratings, and delivery times, while highlighting that relationships
observed in exploratory analysis are not necessarily causal.

The notebook serves as a foundation for further statistical analysis and
machine learning work.

## Author

**Your Name**

Add your GitHub profile or contact details here if you want to make the
repository more personal.
