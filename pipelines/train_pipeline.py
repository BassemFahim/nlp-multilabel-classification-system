from src.data.loader import load_data
from src.preprocessing.cleaner import clean_text
from src.preprocessing.encoder import encode_labels

def run_training():
    df = load_data("data/news.json")
    df = clean_text(df)

    labels, mlb = encode_labels(df)

    # Continue with tokenizer, dataloader, training...