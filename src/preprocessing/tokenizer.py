from transformers import BertTokenizer

def get_tokenizer(model_name):
    return BertTokenizer.from_pretrained(model_name)