from sklearn.metrics import precision_recall_curve


def find_best_threshold(y_true,probs,metric):
    precision , recall , thresholds=precision_recall_curve(y_true,probs)
    f1_scores= 2  * precision * recall / (precision + recall + 1e-9)

    if metric =="f1" :
        # Find index for best f1 score 
        best_idx= f1_scores[:-1].argmax()
    elif metric =="precision" :
        #Set Valid as teue if recall is greater than 0.3
        valid= recall [:-1] > 0.3
        #Find best index where precision is high and rcall is greater than 0.3 if not found find
        # index with best f1
        best_idx=f1_scores[:-1][valid].argmax() if valid.any() else f1_scores[:-1].argmax()

    return thresholds[best_idx],precision[best_idx],recall[best_idx], f1_scores[best_idx]
