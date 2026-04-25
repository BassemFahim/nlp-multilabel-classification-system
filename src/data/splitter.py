from sklearn.model_selection import train_test_split

def split(df):
    return train_test_split(df, test_size=0.2, random_state=42)