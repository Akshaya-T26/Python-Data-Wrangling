# Python Data Wrangling

A data cleaning and preprocessing project using Python, Pandas, and Matplotlib.

## Project Overview

This project focuses on cleaning and transforming a fitness dataset containing exercise duration, date, pulse, maximum pulse, and calories burned.

## Technologies Used

- Python
- Pandas
- Matplotlib

## Dataset

The dataset contains 32 records and 5 columns:

- Duration
- Date
- Pulse
- Maxpulse
- Calories

## Data Cleaning and Processing

- Identified and handled missing values.
- Converted date values into datetime format.
- Removed duplicate records.
- Filtered invalid and unusually long exercise durations.
- Created additional analytical columns.

## Feature Engineering

Three new columns were created:

- `Calories_Per_Minute`: Calories burned per minute.
- `Heart_Rate_Category`: Categorises pulse as High or Normal.
- `Month`: Extracts the month from the exercise date.

## Data Visualization

A scatter plot was generated to analyse the relationship between exercise duration and calories burned.

## Project Structure

```text
Python-Data-Wrangling/
│
├── data/
│   └── data.csv
│
├── python/
│   └── data_wrangling.py
│
└── outputs/
    ├── cleaned_data.csv
    └── duration_vs_calories.png
```

## Results

- Original records: 32
- Records after cleaning: 29
- Final columns: 8
- Missing values after cleaning: 0
- Duplicate records after cleaning: 0

