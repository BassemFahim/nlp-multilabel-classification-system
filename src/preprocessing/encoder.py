from sklearn.preprocessing import MultiLabelBinarizer

def encode_labels(df):
    df['category'] = df['category'].apply(lambda x: [x])
    mlb = MultiLabelBinarizer()
    labels = mlb.fit_transform(df['category'])
    return labels, mlb