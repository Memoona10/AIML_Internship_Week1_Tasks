
# Data Cleaning Report

## Dataset Information
Original rows: 395
Final rows: 395
Rows removed: 0

## Missing Values
Numeric missing values were filled using median.
Categorical missing values were filled using mode.

## Duplicate Values
Duplicate rows were removed.

## Invalid Values
Invalid age and grade values were replaced with missing values
and then filled using median.

## Imputation Comparison
Median MAE: 1.150
KNN MAE: 1.190

## Outlier Analysis
Absences IQR outliers: 15

G3 IQR outliers: 0

## Outlier Treatment
IQR capping and log transformation were compared.

## G3 = 0 Analysis
Students with G3 = 0 were compared with other students
using G1, G2, absences and failures.

## Final Decision
Original dataset was kept unchanged.
Cleaned dataset was saved separately.
