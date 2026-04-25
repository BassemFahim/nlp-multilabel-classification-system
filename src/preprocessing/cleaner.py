def clean_text(df):
    df['text'] = df['headline'] + " " + df['short_description']
    df = df.dropna(subset=['text', 'category'])
    return df