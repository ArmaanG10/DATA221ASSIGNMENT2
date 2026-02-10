import pandas as pd

def question_5():
    df = pd.read_csv('student.csv')

    def get_band(grade):
        if grade < 9:
            return 'Low'
        elif 10 <= grade <= 14:
            return 'Medium'
        elif grade >= 15:
            return 'High'
        return 'Other'

    df['grade_band'] = df['grade'].apply(get_band)

    summary = df.groupby('grade_band').agg(
        num_students=('grade', 'count'),
        avg_absences=('absences', 'mean'),
        pct_internet=('internet', lambda x: (x == 1).mean() * 100)
    )

    summary.to_csv('student_bands.csv')
    print(summary)


question_5()