import pandas as pd

def question_6():
    df = pd.read_csv('crime.csv')
    df['risk'] = df['ViolentCrimesPerPop'].apply(lambda x: 'High-Crime' if x >= 0.50 else 'LowCrime')

    result = df.groupby('risk')['PctUnemployed'].mean()
    print("Average Unemployment Rate:")
    print(result)


question_6()