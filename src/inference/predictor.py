import torch

class Predictor:
    def __init__(self, model, tokenizer, mlb):
        self.model = model
        self.tokenizer = tokenizer
        self.mlb = mlb

    def predict(self, text):
        inputs = self.tokenizer(text, return_tensors="pt", truncation=True)
        outputs = self.model(**inputs)
        preds = (outputs.detach().numpy() > 0.5).astype(int)
        return self.mlb.inverse_transform(preds)