import re
from sklearn.pipeline import make_pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Tiny, inspectable training set. Add real, anonymized tickets before deployment.
examples = {
    "quote": ["please quote a price", "buy units", "order desks", "cost of chairs", "pricing for lamps"],
    "returns": ["return my order", "refund please", "damaged item", "exchange broken chair", "money back"],
    "delivery": ["track shipment", "where is my order", "delivery date", "shipping status", "late parcel"]
}
texts = [text for group in examples.values() for text in group]
labels = [label for label, group in examples.items() for _ in group]
classifier = make_pipeline(TfidfVectorizer(), LogisticRegression(C=5)).fit(texts, labels)
inventory = {"desk": (12900, 7), "chair": (8900, 15), "lamp": (3900, 6)}


def plan(message):
    probabilities = classifier.predict_proba([message])[0]
    intent = classifier.classes_[probabilities.argmax()]
    trace = [f"{name} {p:.0%}" for name, p in zip(classifier.classes_, probabilities)]
    result = dict(intent=str(intent), trace=trace, draft="", ready=False)
    if probabilities.max() < .45:
        result.update(intent="Review", draft="Please clarify the request.")
    elif intent == "quote":
        # Only a single explicit line item can reach the approval step.
        pairs = re.findall(r"\b([1-9]\d*) +(desk|chair|lamp)s?\b", message.lower())
        if len(pairs) != 1 or len(re.findall(r"\d+", message)) != 1 or re.search(r"[.\-]\d|\band\b|\bor\b", message.lower()):
            result["draft"] = "Specify one item and a positive quantity, e.g. Quote 3 chairs."
            return result
        count, item = pairs[0]
        cents, available = inventory[item]
        result["trace"].append(f"{available} available at €{cents/100:.2f} each")
        if len(count) > 4 or int(count) > available:
            result["draft"] = "Insufficient stock. Review alternatives."
        else:
            result.update(ready=True, draft=f"Quotation · {count} × {item}\nTotal EUR {int(count)*cents/100:.2f}\nSubject to stock confirmation.")
    elif intent == "delivery":
        result.update(ready=True, draft="Please share your order reference so we can check shipment status.")
    else:
        result.update(ready=True, draft="Please send your order reference and the reason for the return for review.")
    return result
