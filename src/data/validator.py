def validate_data(df):
    assert 'headline' in df.columns
    assert 'category' in df.columns
    return True