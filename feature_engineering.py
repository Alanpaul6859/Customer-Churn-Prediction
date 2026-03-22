def engineer_features(df):
    df['CLV'] = df['MonthlyCharges'] * df['tenure']
    return df
