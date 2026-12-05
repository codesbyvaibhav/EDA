import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('zomato_dataset.csv')

df.head()

df.info()


# Important Conclusion from here:
# Rating, Avg. Price, Avg. Delivery Time are not numeric right now.

df.shape

df.columns

"""# 1. Columns Data Types

Categorial => Location, Rating(values are in string)

Numerical => Average Price, Average Delivery Time

Mixed => Restraunt Name, Cuisine, Safety Measure

# 2. Univariate Analysis

a) Location
"""

df['Location'].describe()    # Kolkata has most no. of restraunts.

df['Location'].value_counts()

df['Location'].value_counts().plot(kind='bar')

df['Location'].value_counts().head(5).plot(kind='pie', autopct='%0.1f%%')

df['Location'].isna().sum()    # Only one value is missing

df[df['Location'].isna()]      # Only restraunt name is available, otherwise everything is missing. Should be deleted.

df.dropna(subset=['Location'], inplace=True)

"""# Conclusions on Location



*   Kolkata has most no. of restraunts.
*   Kanupur has 2nd most no. of restraunts.
*   Darjelling & Manali has the least no. of restraunts.

b) Rating

Right now rating is in string object, not in numeric.
"""

df['Rating'].describe()

df['Rating'].value_counts()

df['Rating'] = df['Rating'].replace({'New' : '0'})

# now rating = 0 means ===> new restraunt

df['Rating'].value_counts().plot(kind='bar')

plt.figure(figsize=(16, 10))
sns.countplot(data=df, x='Rating')

# Converting Rating col from string to numeric

df['Rating'] = pd.to_numeric(df['Rating'], errors='coerce')

df['Rating'].isna().sum()

"""# Conclusions - Rating


*   Rating of 4 is most common.
*   There are total 1853 newly rated restraunts.
*   No missing values.
*   Data is in string.
*   May add new col - rating_type

c) Average Price
"""

df['Average Price'].describe()

df['Average Price'].value_counts()

df['Average Price'] = df['Average Price'].str.replace(
    r'[^\d.]', '',
    regex=True
)

df['Average Price']  = pd.to_numeric(df['Average Price'], errors='coerce')

df['Average Price'].describe()

# Min avg. price = 10
# Max avg. price = 1600
# Median = 150

df['Average Price'].plot(kind='hist')
plt.grid()

# Mostly restraunts have avg price between 10-170

df['Average Price'].plot(kind='kde')

df['Average Price'].skew()

# Highly positively skew --- Mean > Median > Mode

df['Average Price'].plot(kind='box')

df['Average Price'].value_counts().plot(kind='bar')

df['Average Price'].isna().sum()

df[df['Average Price'].isna()]

"""# Conclusions - Average Pricing


*   Mostly restraunts have average pricing between 10-170
*   Distribution is positively skewed - means data is mostly concentrated in
    lower avg. price.
*   There are 18 missing value, which may be filled on the basis of cuisine or restraunt or rating.
*   May add a new col - avg_price_type => low, med, high

d) Average Delivery Time

Right now, avg delivery time col contains mix values including closing and opening time.

First let's extract avg. delivery time where it is given.
"""

df['Average Delivery Time'].head(20)

df['Delivery Minutes'] = df['Average Delivery Time'].str.extract(
    r'(\d+)\s*mins?'
)

# Where there is no matching, it returns NaN.


# Converting it to numeric.
df['Delivery Minutes'] = pd.to_numeric(df['Delivery Minutes'], errors='coerce')

# - (\d+) → One or more digits and captures them.
# - \s* → Zero or more spaces.
# - min → The word min.
# - s? → An optional s.

df['Delivery Minutes'].describe()


# Avg delivery minutes = 33 min
# Max delivery minutes = 190 min

df['Delivery Minutes'].value_counts()

df['Delivery Minutes'].plot(kind='kde')

# Right SKewed => Higher data concentration on lower delivery minutes.

df['Delivery Minutes'].skew()         # Most values are concentrated toward the lower side.

df['Delivery Minutes'].plot(kind='hist', bins=[0, 10, 20, 30, 40, 50, 60, 70, 80, 90])
plt.grid()


# Mostly restraunts have delivery minutes of approx 20 to 40.

df['Delivery Minutes'].isna().sum()

"""# Conclusions - Delivery Minutes


*   Avg. delivery minutes - 33 mins
*   Distribution is positively skewed.
*   Max. delivery time is 190 mins.
*   Mostly restraunts have delivery minutes of approx 20 to 40.
*   4681 values are NaN, may fill it on the basis of city, rating, restraunt.
*   May create another col - delivery_fast => 0 or 1

e) Cuisine
"""

df['Cuisine'].describe()

df['Cuisine'].value_counts()

"""Extracting every single cuisine from each restraunt to analyze more deeply."""

Cuisine = df['Cuisine'].dropna().str.split(",").explode().str.strip()

Cuisine.reset_index(drop=True, inplace=True)

Cuisine.value_counts()

# Most Restraunts serves North Indian cuisine.
# Fast food with chinese is 2nd most served cuisine.

plt.figure(figsize=(16, 10))
sns.countplot(data=Cuisine.head(2000))

df['Cuisine'].isna().sum()

"""# Conclusions - Cuisine

*   Most common cuisine is North Indian.
*   2nd most common cuisine is Fast Food
*   19 values are missing, may be filled by analyzing restraunt name and city.

f) Restraunt Name
"""

df['Restaurant Name'].value_counts()


#Baskin Robins & Grameen Kulfi are most occured.

df['Restaurant Name'].describe()

df['Restaurant Name'].isna().sum()

"""# Conclusions - Restraunt Name

*   Most occured restraunt is Baskin Robins.
*   No missing value.

#Bivariate Analysis

a) Rating vs Location    ---> num vs cat
"""

# Extracted top 10 locations.

top_locations = df['Location'].value_counts().head(10).index

ax = sns.barplot(
    data=df[df['Location'].isin(top_locations)],
    x='Location',
    y='Rating',
    order=top_locations,
    errorbar=None
)
ax.set_ylim(0, 5)
ax.set_yticks(range(6))
ax.set_yticklabels(range(6))

plt.xticks(rotation=45)

ax.set_yticks([0, 1, 2, 3, 4,5])

df.groupby('Location')['Rating'].mean().sort_values(ascending=False)

# Locations with best avg. ratings are - Delhi NCR(4.09), Mumbai(4.05), Pune(4.05), Hyderabad(4.04) and Bangalore(4.04).

"""# Conclusions  -- Location vs Rating


*   Delhi NCR has the most avg. rating - 4.09

b) Rating vs Average Price
"""

sns.scatterplot(data=df, x='Average Price', y='Rating')    # No as such conclusion

df[['Average Price', 'Rating']].corr()           # almost zero correlation btw avg price and rating.

"""# Conclusions - Avg Price vs Rating


*   No as such conclusion.

c) Rating vs Restaurant Name
"""

df.groupby('Restaurant Name')['Rating'].mean().sort_values(ascending=False)

"""# Conclusions - Restraunt name vs Ratings

Highly rated restraunts with avg rating of 4.9 are:

Rambhai Special Butter Patties

Rasoi Ghar Se

Hangyo Ice Cream

d) Rating vs Delivery Minutes
"""

delivery_df = df.dropna(
    subset=['Delivery Minutes', 'Rating']
)

sns.scatterplot(data=delivery_df, x='Rating', y='Delivery Minutes')     # no as such conclusion

df.groupby('Rating')['Delivery Minutes'].mean().sort_values()    # here it seems that less delivery time restraunts have hgiher rating.

df[['Rating', 'Delivery Minutes']].corr()     # Here it proves that there is almost zero correlation between them.

"""# Conclusion - Avg Delivery Time vs Rating
*   There is no linear relationship between Avg delivery time and rating.

e) Rating vs Cuisine
"""

cuisine_rating = df[['Cuisine', 'Rating']].dropna().copy()

cuisine_rating['Cuisine'] = cuisine_rating['Cuisine'].str.split(',')

cuisine_rating = cuisine_rating.explode('Cuisine')

cuisine_rating['Cuisine'] = cuisine_rating['Cuisine'].str.strip()

cuisine_rating.groupby('Cuisine')['Rating'].agg(['mean', 'count']).sort_values(by='count',ascending=False).head(25)

top_cuisine_rating = cuisine_rating.groupby('Cuisine')['Rating'].agg(['mean', 'count']).sort_values(by='count',ascending=False).head(25)

top_cuisine_rating.plot(kind='bar')
plt.xticks(rotation=90)
plt.grid()

"""# Conclusion - Cuisine vs Rating

NO as such conlusion because restarunts with high ratings have very less count of rating.

f) Avg Price vs Location
"""

df.groupby('Location')['Average Price'].mean().sort_values()

df.groupby('Location')['Average Price'].mean().sort_values().head(25).plot(kind='bar')

df.groupby('Location')['Average Price'].agg(['mean', 'count']).sort_values(by='mean')

location_stats = df.groupby('Location')['Average Price'].agg(['mean', 'count']).sort_values(by='mean', ascending=False)
location_stats = location_stats[location_stats['count'] > 40]

sns.barplot(data=location_stats.head(20), x='Location', y='mean')
plt.xticks(rotation=90)
plt.grid()
plt.title('Top 20 Expensive Locations')

# Junagadh has the lowest avg price - 121
# Shimla has the highest avg price - 334
# Goa also have high avg price of 268 as conpared to no. of restraunts.

"""g) Avg Price vs Cuisine"""

df['Cuisine'] = df['Cuisine'].str.strip()

cuisine_price = df[['Cuisine', 'Average Price']].dropna().copy()

cuisine_price['Cuisine'] = cuisine_price['Cuisine'].str.split(',')

cuisine_price = cuisine_price.explode('Cuisine')

cuisine_price['Cuisine'] = cuisine_price['Cuisine'].str.strip()

cuisine_price = cuisine_price.reset_index(drop=True)

cuisine_price = cuisine_price[(cuisine_price['Cuisine'].notna()) & (cuisine_price['Cuisine'] != "")]

# Finding cuisines with considerable no. of observations with high avg. prices

cuisine_stats = cuisine_price.groupby('Cuisine')['Average Price'].agg(['mean', 'count'])

cuisine_stats = cuisine_stats[cuisine_stats['count'] >= 35].sort_values(by='mean', ascending=False).head(20)

cuisine_stats.plot(kind='bar', y='mean')

# Goan has the highest avg price of around 280 with atleast 35 observation count.

cuisine_price.groupby('Cuisine')['Average Price'].agg(['mean', 'count']).sort_values(by='count', ascending=False)

# North Indian Avg Price is 178
# Fast Food Avg Price is 172
# Chineese Avg Price is 179

"""# Conclusions - Avg Price vs Cuisines
*   North Indian Avg Price is 178
*   Fast Food Avg Price is 172
*   Chineese Avg Price is 179
*  Goan cuisine has the highest average listed price (approximately ₹280) among cuisines with at least 35 entries.

h) Avg Price vs Delivery Minutes
"""

price_minutes = df[['Average Price', 'Delivery Minutes']].dropna().copy()

price_minutes_stats = price_minutes.groupby('Average Price')['Delivery Minutes'].mean().reset_index()

sns.scatterplot(data=price_minutes_stats, x=price_minutes_stats['Delivery Minutes'], y = price_minutes_stats['Average Price'])

sns.regplot(data=price_minutes_stats, x=price_minutes_stats['Delivery Minutes'], y = price_minutes_stats['Average Price'])

price_minutes_stats.corr()

# Slight positive correlation between avg price and delivery minutes.

"""i) Location vs Delivery Minutes"""

df.groupby('Location')['Delivery Minutes'].agg(['mean', 'count']).sort_values(by='mean').dropna()

location_time_stats = df.groupby('Location')['Delivery Minutes'].agg(['mean', 'count']).sort_values(by='mean').dropna().reset_index()

location_time_stats.plot(kind='bar',x='Location', y='mean', figsize=(16, 10))

# Bhavnagar has the lowest avg delivery minutes - 20 mins
# Motihari has the highest avg delivery minutes - 51 mins

"""# Conclusions - Location vs Delivery Minutes


*   Bhavnagar has the lowest avg delivery minutes - 20 mins
*   Motihari has the highest avg delivery minutes - 51 mins

# Multivariate Analysis

a) Avg Price, Avg Delivery Time, Rating
"""

corr =df[['Average Price', 'Delivery Minutes', 'Rating']].dropna().corr()


# no significant relationship between any one them.

corr

# Correlation Heatmap

sns.heatmap(corr, annot=True, cmap='viridis')

top_10_locations = df['Location'].value_counts().head(10).index

sns.scatterplot(

    data=df[df['Location'].isin(top_10_locations)],
    x='Average Price',
    y='Delivery Minutes',
    size='Rating',
    hue='Rating'
)

"""# Conclusions - Avg Price, Avg Delivery Time, Rating
Most restraunts have avg deliveyr time between 10 to 70 minutes while having avg price between 50 to 400.


Otherwise no such great observation to be noted.

b) Avg Price, Rating, Location
"""

top_5_locations = df.groupby('Location')['Restaurant Name'].count().sort_values(ascending=False).head(5).index

sns.scatterplot(
    data=df[df['Location'].isin(top_5_locations)],
    x='Average Price',
    y='Rating',
    hue='Location',
    alpha=0.7
)

df[df['Location'].isin(top_5_locations)]

"""# Conclusion- Avg Price, Avg Delivery Time, Rating

No such evidence or relationship.
"""

# Handling missing values

# Missing values are in -> Rating, Cuisine, Average Price, Delivery Minutes

"""1) Rating"""

df['Rating'].isna().any()

df['Rating'] = df['Rating'].replace(0, np.nan)

sns.kdeplot(data=df, x='Rating')

df['Rating'].skew()

df2 = df.copy()

df2.dropna(subset=['Rating'], inplace=True)

restaurant_rating = df2.groupby('Restaurant Name')['Rating'].median()

df['Rating'] = df['Rating'].fillna(
    df['Restaurant Name'].map(restaurant_rating)
)

df['Rating'].isna().sum()

cuisine_median = df.groupby('Cuisine')['Rating'].median().dropna()

df['Rating'] = df['Rating'].fillna(
    df['Cuisine'].map(cuisine_median)
)

df['Rating'].isna().sum()

location_median = df.groupby('Location')['Rating'].median().dropna()

df['Rating'] = df['Rating'].fillna(
    df['Location'].map(location_median)
)

df['Rating'].isna().sum()


# Now there are no missing values in rating

"""Missing ratings were handled using hierarchical median imputation. First, restaurant-wise median ratings were used,
followed by cuisine-wise median ratings and finally location-wise median ratings. This reduced missing rating values from 5,887 to zero.

2) Cuisine
"""

df['Cuisine'].isna().sum()/len(df)*100

"""The Cuisine column contains approximately 0.04% missing values, indicating that almost all restaurant records have cuisine information. Since the proportion is extremely small, these missing values can be dropped rather than imputed.

```
# This is formatted as code
```


"""

df.dropna(subset=['Cuisine'], inplace=True)

"""3. Average Price"""

df['Average Price'].isna().sum()/len(df)*100

"""The Average Ratig column also contains approximately 0.04% missing values, indicating that almost all restaurant records have Average Price information. Since the proportion is extremely small, these missing values can be dropped rather than imputed.

"""

df.dropna(subset=['Average Price'], inplace=True)

"""4. Delivery Minutes"""

df['Delivery Minutes'].isna().sum()/len(df)*100

# 10% missing values

sns.kdeplot(data=df, x='Delivery Minutes')     # Positive Skewed

# Group by Restaurant

restaurant_median = df.groupby('Restaurant Name')['Delivery Minutes'].median().dropna()

df['Delivery Minutes'].fillna(
    df['Restaurant Name'].map(restaurant_median),
    inplace=True
)

df['Delivery Minutes'].isna().sum()/len(df)*100


# Now it is 8.4%

# Group by Location

location_minutes_median = df.groupby('Location')['Delivery Minutes'].median().dropna()

df['Delivery Minutes'].fillna(
    df['Location'].map(location_minutes_median),
    inplace = True
)

df['Delivery Minutes'].isna().sum()/len(df)*100

# Now there are no missing values

df.isna().any()

"""# Outlier Detection


There are some outliers in each numerical column but they are meaningful and can be genuine, that is why we have not removed it.

Now no column has any missing value.
"""

def detect_outliers(column):

  Q1 = df[column].quantile(0.25)
  Q3 = df[column].quantile(0.75)

  IQR = Q3 - Q1

  lower = Q1 - 1.5 * IQR
  upper = Q3 + 1.5 * IQR

  outliers = df[
      (df[column] > upper) |
      (df[column] < lower)
  ]

  print('Column:', column)
  print('Lower Bound:', lower)
  print('Upper Bound:', upper)
  print('Outliers:', len(outliers))

detect_outliers('Average Price')

detect_outliers('Delivery Minutes')

detect_outliers('Rating')

"""There are many outliers in numerical columns but they all are meaningful in their own way, so cannot remove it."""