import pandas as pd


def question_4():
    df = pd.read_csv('student.csv')
    filtered = df[(df['studytime'] >= 3) & (df['internet'] == 1) & (df['absences'] <= 5)]

    filtered.to_csv('high_engagement.csv', index=False)
    print(f"Students saved: {len(filtered)}")
    print(f"Average grade: {filtered['grade'].mean():.2f}")


question_4()