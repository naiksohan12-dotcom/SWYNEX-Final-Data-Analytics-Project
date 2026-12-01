# SWYNEX Final Project - Student Depression Analytics Case Study

## 1. Problem Statement
Student mental health is a growing concern for colleges. This project analyses a
survey dataset of 4,464 students to find which factors are associated with
depression, so that support programs can be targeted better.

**Questions:**
1. What share of students are labelled as depressed?
2. Which student groups show higher depression rates?
3. Is the data reliable enough to build on?

## 2. Dataset Information
- Source: Student Depression Detection Dataset (public, Kaggle)
- Size: 4,464 rows, 13 columns
- Columns: gender, age, family background, relationship status, marital status,
  living style, current semester, CGPA, friend circle, health condition,
  cost without study, home division, depression (Yes/No)

## 3. Data Cleaning (Python, pandas)
**Audit:** 0 missing values, 0 duplicates. Real problems were data types,
naming and suspicious values.

**Changes:**
- Column names converted to lowercase
- Whitespace stripped, "Rich class" renamed to "Upper class"
- friend_circle and depression converted from Yes/No to 1/0
- Categorical columns typed; health_condition set as ordered
- CGPA rounded to 2 decimals
- 55 suspicious rows flagged (not deleted): semester 0 (42), semester above 12 (1),
  zero cost (2), under-20 but married/separated (10)
- New columns: age_group, any_flag and flag columns

## 4. Exploratory Analysis
Overall depression rate: **26.9%** (1,201 of 4,464 students).

| Group | Depression rate |
|---|---|
| Single | 35.9% |
| In a Relationship | 11.5% |
| No friend circle | 34.3% |
| Has friend circle | 24.0% |
| Lower Middle class | 30.6% |
| Upper class | 17.6% |
| Age 17-20 | 33.8% |
| Age 24-26 | 24.1% |
| Female / Male | 26.6% / 27.3% |

Correlations with depression are weak (CGPA -0.10, friend circle -0.10);
age, semester and cost are close to zero.

**Anomaly:** health_condition splits perfectly (Critical 100%, Good 0%).
This is unusual for real survey data. It may be tied to the depression label,
so it should be excluded or treated carefully before any predictive modelling.

(Charts are in the `charts/` folder.)

## 5. Dashboard (Power BI)
Interactive dashboard with 4 KPIs, 5 charts and 4 slicers (gender, age group,
family background, relationship status).

![Overview](screenshots/dashboard_overview.png)
![Filtered](screenshots/dashboard_filtered-1.png)
![Filtered](screenshots/dashboard_filtered-2.png)
![Filtered](screenshots/dashboard_filtered-3.png)

## 6. Key Business Insights
1. **Isolation is a risk marker.** Single students and those without a friend
   circle show noticeably higher rates. Peer-connection programs (clubs,
   mentoring, orientation groups) could be targeted at them.
2. **Younger students (17-20) need early support.** Their rate is higher than
   24-26-year-olds, so first-year onboarding is a good place for outreach.
3. **Lower-income students are higher risk.** Financial support and counselling
   access could be prioritised for them.
4. **Gender is not a differentiator** in this data, so programs need not be
   gender-specific.
5. **Data quality matters.** The perfect split in health_condition shows why
   features must be validated before building any model.

## 7. Limitations
- Findings show association, not causation.
- Survey data from one region; may not generalise.
- The 27-30 age group has only 145 students.
- Flagged rows were kept; their effect was not tested.

## 8. Tools
Python (pandas, matplotlib, seaborn), Power BI Desktop, VS Code.

## 9. Repository Structure
(see folder tree above)