import pandas as pd
import numpy as np

dataset = pd.read_csv("StudentPerformanceFactors.csv")
dataset.head()

#inspection of data structure
print("shape is : " + str(dataset.shape))
print("\nobject type is:" ,dataset.dtypes)
print("\ncolumns names are:" , dataset.columns)

#numerical values and categorical values
numerical_values = dataset.select_dtypes(include="number")
categorical_values = dataset.select_dtypes(exclude="number")

print("Numerical variables:", numerical_values)
print("Categorical variables:", categorical_values)

#examine outcomes of each categorical data
all_categorcial_factor = categorical_values.columns
for category in all_categorcial_factor:
  print(category,dataset[category].unique())

#After inspect some attributes of data, we can start Data cleaning
#1.check are there missing values (Yes, we can get the answer from the above output),how many missing values are there, in both abosolute amount
#and in the percent form
ds_checking = dataset.isna()
print(ds_checking)
#to see the dataframe of labeling missing values as True

each_column_missing = dataset.isna().sum()
#to see the series that each column has how many missing value

percentage_list = []
for column in dataset.columns:
    missing = dataset[column].isna().sum()
    total = len(dataset[column])
    percentage = missing / total * 100
    percentage_list.append(percentage)

percentage_series = pd.Series(percentage_list,index=dataset.columns)

missing_summary = pd.DataFrame({'missing count':each_column_missing,'missing percentage':percentage_list,},index=dataset.columns)

missing_summary

# Fill missing values with the mode of each column

cleaned_dataset = dataset.copy()

missing_columns = [
    "Teacher_Quality",
    "Parental_Education_Level",
    "Distance_from_Home"
]

for column in missing_columns:
    mode_value = cleaned_dataset[column].mode()[0]
    cleaned_dataset[column] = cleaned_dataset[column].fillna(mode_value)

cleaned_dataset

#Data cleaning
#2.check if there is invalid data using cleaned_dataset.
valid_ranges = {"Hours_Studied": (0, float("inf")),"Attendance": (0, 100),"Sleep_Hours": (0, 24),"Tutoring_Sessions": (0, float("inf")),
    "Physical_Activity": (0, float("inf")),"Previous_Scores": (0, 100),"Exam_Score": (0, 100)}

for column in valid_ranges:
    minimum = valid_ranges[column][0]
    maximum = valid_ranges[column][1]

    invalid_num = ((cleaned_dataset[column] < minimum) |(cleaned_dataset[column] > maximum)).sum()

    print(column, ":", invalid_num)

#check what is the invalid data
index = cleaned_dataset[(cleaned_dataset["Exam_Score"] < 0) |(cleaned_dataset["Exam_Score"] > 100)].index
print(cleaned_dataset.loc[index]["Exam_Score"])

#I decided to keep this observation because an exam score of 101 may be reasonable if the student received bonus points.
# I will keep this observation for now and revisit it if necessary during the analysis.

#Data cleaning
#3.label if there is outliers in each numerical data
# Detect outliers in all numerical variables

# Detect outliers using the IQR method

lower_bound_list = []
upper_bound_list = []
outlier_count_list = []

for column in numerical_values.columns:

    Q1 = cleaned_dataset[column].quantile(0.25)
    Q3 = cleaned_dataset[column].quantile(0.75)
    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR

    outlier_count = ((cleaned_dataset[column] < lower_bound) |(cleaned_dataset[column] > upper_bound)).sum()

    lower_bound_list.append(lower_bound)
    upper_bound_list.append(upper_bound)
    outlier_count_list.append(outlier_count)

outliers_summary = pd.DataFrame({"lower bound":lower_bound_list,"upper bound":upper_bound_list,"outlier count":outlier_count_list},
                                index=numerical_values.columns)
outliers_summary

#Now we are done with the data cleaning, and we can start solving the research questions
#1.Is there a positive correlation between attendance and exam scores? We will determine the correlation between attendance and exam score.
covariance = cleaned_dataset['Attendance'].cov(cleaned_dataset['Exam_Score'])
A_std = cleaned_dataset['Attendance'].std()
E_std = cleaned_dataset['Exam_Score'].std()
correlation = covariance / (A_std *E_std)
correlation
# The correlation coefficient is approximately 0.5811,indicating a moderate positive correlation between attendance and exam scores.
# This result supports our hypothesis that students with higher attendance tend to achieve higher exam scores.

#2.How do exam scores vary across different attendance groups?
cleaned_dataset["Attendance"].describe()
cleaned_dataset['attendance_rate'] = pd.cut(cleaned_dataset['Attendance'],bins = [60,70,80,90,101], labels= ['low rate','moderate rate','high rate','extreme high'],
                                            right = False)
group_summary = pd.DataFrame(cleaned_dataset.groupby('attendance_rate')['Exam_Score'].agg(["mean", "median", "std","min", "max"]))
group_summary

#3.Is attendance still associated with exam performance among students with similar study hours?
cleaned_dataset["Hours_Studied"].describe()
cleaned_dataset["study_hours_group"] = pd.cut(cleaned_dataset["Hours_Studied"], bins=[0, 16, 20, 24, float("inf")],
                                              labels=["low", "moderate", "high", "very high"],right=False)
# Calculate the correlation within each study hours group

group_list = ["low", "moderate", "high", "very high"]

count_list = []
mean_hours_list = []
min_hours_list = []
max_hours_list = []
correlation_list = []

for group in group_list:

    group_data = cleaned_dataset[cleaned_dataset["study_hours_group"] == group]#boolean masking

    count = len(group_data)
    mean_hours = group_data["Hours_Studied"].mean()
    min_hours = group_data["Hours_Studied"].min()
    max_hours = group_data["Hours_Studied"].max()

    correlation = group_data["Attendance"].corr(group_data["Exam_Score"])

    count_list.append(count)
    mean_hours_list.append(mean_hours)
    min_hours_list.append(min_hours)
    max_hours_list.append(max_hours)
    correlation_list.append(correlation)

study_hours_summary = pd.DataFrame({"count": count_list, "mean study hours": mean_hours_list,"min study hours": min_hours_list,
                                        "max study hours": max_hours_list, "correlation": correlation_list}, index=group_list)
study_hours_summary

#4.Can students with lower attendance but longer study hours achieve similar exam scores to students with higher attendance?
mean_score_summary = pd.pivot_table(cleaned_dataset,index="attendance_rate",columns="study_hours_group",values="Exam_Score",aggfunc="mean",
                                    observed=True)
mean_score_summary

mean_score_summary.style.background_gradient(cmap="Blues",axis=None).format("{:.2f}")
