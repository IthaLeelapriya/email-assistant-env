import json

def grade(pred, truth):
    pred = pred.strip().lower()
    truth = truth.strip().lower()

    if pred == truth:
        return 1.0

    if truth in pred:
        return 0.5

    try:
        pred_json = json.loads(pred)
        truth_json = json.loads(truth)
        return 1.0 if pred_json == truth_json else 0.0
    except:
        pass

    return 0.0