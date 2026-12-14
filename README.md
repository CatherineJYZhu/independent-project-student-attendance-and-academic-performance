# independent-project-student-attendance-and-academic-performance

## Research Objective

This project aims to explore the relationship between personal factors ( mainly attendance) and academic performance. It also examines other factors, such as study hours, previous exam scores, motivation, and family background, to better understand differences in academic performance.

## Research Hypothesis

Students with higher attendance rates are expected to achieve higher exam scores. However, attendance may not be the only important factor associated with academic performance.

## Research Questions

1. Is there a positive correlation between attendance and exam scores?

2. How do exam scores vary across different attendance groups?

3. Is attendance still associated with exam performance among students with similar study hours?

4.  Can students with lower attendance but longer study hours achieve similar exam scores to students with higher attendance?



## Dataset

- **Source:** [Student Performance Factors — Kaggle](https://www.kaggle.com/datasets/lainguyn123/student-performance-factors)
- **Number of records:** 6,607
- **Number of variables:** 20
- **File format:** CSV
- **License:** CC0: Public Domain

The dataset is reported to contain synthetic student data. Therefore, the findings describe patterns within this dataset and should not be generalized to real student populations or interpreted as causal relationships.

## Conclusion

The results support the original hypothesis. Attendance has a moderate positive correlation with exam scores (r = 0.5811). From the lowest to the highest attendance group, the mean exam score rose from 64.21 to 70.11, and the median rose from 64 to 70.

The positive correlation remained consistent across all four study-hour groups, ranging from 0.62 to 0.67. This suggests that differences in study hours alone do not fully explain the relationship between attendance and exam scores.

Students with lower attendance who studied longer sometimes achieved similar or even higher average scores than students with higher attendance who studied less. For example, students with 60–69% attendance who studied at least 24 hours averaged 66.38, compared with 65.79 for students with 80–89% attendance who studied fewer than 16 hours. This suggests that longer study hours may partially compensate for lower attendance.

Overall, both attendance and study hours were positively associated with exam scores. Students in the highest attendance and study-hour groups had the highest average score of 72.56.

## Limitations

1. **Uncertainty about the highest exam score.** The highest recorded score was 101, which exceeds the expected maximum of 100. I kept this observation because the student may have earned a bonus point. Without information about the grading policy, I could not tell whether the score reflected extra credit or a data entry error.

2. **Correlation does not imply causation.** The analysis shows an association between attendance and exam scores, but it cannot establish whether attending more classes improves scores. Factors such as motivation, previous performance, and family background may influence both attendance and exam scores. Assessing a causal effect would require a study design that accounts for these factors and tracks how attendance and performance change over time.

3. **Grouping can hide differences between students.** Students in the highest study-hour group studied anywhere from 24 to 44 hours. Comparing students within this group still leaves substantial differences in study time. Choosing different cutoffs for attendance or study hours could also change the group averages and correlations.

## Tools and Libraries

- Python
- Pandas
- NumPy
- Matplotlib (planned)

## Project Status

In progress.
