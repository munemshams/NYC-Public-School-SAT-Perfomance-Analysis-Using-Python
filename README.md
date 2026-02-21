**NYC Public School SAT Performance Analysis**

This project analyzes SAT performance across New York City public high schools. Using the provided schools.csv dataset, the script answers three key educational performance questions:

- Which NYC schools have the best math results?

- Which are the top 10 performing schools based on total SAT scores?

- Which borough shows the largest variation (standard deviation) in SAT performance?

**Dataset Description**

The dataset contains NYC public school SAT averages across the following variables:

school_name: Name of the school

borough: NYC borough the school belongs to

average_math: Average SAT math score (max 800)

average_reading: Average SAT reading score (max 800)

average_writing: Average SAT writing score (max 800)

Each SAT section is scored out of 800, giving a total possible SAT score of 2400.

**Analysis Steps**

1. Best Math-Performing Schools

To determine schools with strong math performance, we filtered for schools where average_math ≥ 640, representing 80% of the maximum score.

The result is saved as:

best_math_schools

containing:

school_name

average_math Sorted by math performance in descending order.

2. Top 10 Schools by Total SAT Score

We computed a new variable:

total_SAT = average_math + average_reading + average_writing

Then sorted to find the top 10 highest-scoring schools.

The result is saved as:

top_10_schools

containing:

school_name

total_SAT

3. Borough With the Largest SAT Score Variation

We grouped the dataset by borough and calculated:

Number of schools (num_schools)

Average SAT score (average_SAT)

Standard deviation of SAT score (std_SAT)

We then selected the borough with the largest standard deviation, indicating the widest differences in school performance.

Results are stored in:

largest_std_dev

This DataFrame contains a single row with:

borough

num_schools

average_SAT

std_SAT (All statistics rounded to 2 decimals.)

**Files in This Project**

- schools.csv   — Dataset used for analysis

- analysis.py   — Python script containing all computations

- best_math_schools.csv — Schools with average math ≥ 640, sorted by math score

- top_10_schools.csv — Top 10 schools by total SAT score

- largest_std_dev.csv — Borough with the largest standard deviation of total SAT, plus summary stats

**Summary**

This project provides:

Identification of NYC schools excelling in math

Ranking of the top 10 schools by overall SAT performance

Insight into borough-level variation in performance
