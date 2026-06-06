import pandas as pd

def calculate_demographic_data(print_data=True):
    df = pd.read_csv("adult.data.csv")

    race_count = df['race'].value_counts()

    avg_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    percentage_bachelors = round(
        (df['education'] == 'Bachelors').mean() * 100, 1
    )

    higher_edu = df[df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

    lower_edu = df[~df['education'].isin(['Bachelors', 'Masters', 'Doctorate'])]

    higher_edu_rich = round((higher_edu['salary'] == '>50K').mean() * 100, 1)
    lower_edu_rich = round((lower_edu['salary'] == '>50K').mean() * 100, 1)

    min_work = df['hours-per-week'].min()
    min_workers = df[df['hours-per-week'] == min_work]

    rich_percentage = round(
        (min_workers['salary'] == '>50K').mean() * 100, 1
    )

    country_salary = df[df['salary'] == '>50K']['native-country'].value_counts()
    top_country = country_salary.idxmax()
    top_country_percentage = round(
        (df[df['native-country'] == top_country]['salary'] == '>50K').mean() * 100, 1
    )

    occupation = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    top_IN_occupation = occupation['occupation'].value_counts().idxmax()

    if print_data:
        print("Race count:\n", race_count)
        print("Average age of men:", avg_age_men)
        print("Bachelors %:", percentage_bachelors)
        print("Higher edu rich %:", higher_edu_rich)
        print("Lower edu rich %:", lower_edu_rich)
        print("Min work rich %:", rich_percentage)
        print("Top country:", top_country)
        print("Top country %:", top_country_percentage)
        print("Top India occupation:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': avg_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_edu_rich,
        'lower_education_rich': lower_edu_rich,
        'min_work_hours': min_work,
        'rich_percentage': rich_percentage,
        'highest_earning_country': top_country,
        'highest_earning_country_percentage': top_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }