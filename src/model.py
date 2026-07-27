from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score ,precision_score ,f1_score,confusion_matrix,classification_report,recall_score
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
from xgboost import XGBClassifier
from model_functions import find_best_threshold
import numpy as np

def run_logistic_regression(X_train,X_test,y_train,y_test):
    model=LogisticRegression(max_iter=500000,class_weight="balanced")
    model.fit(X_train,y_train)
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    recall=recall_score(y_test,y_pred)
    base_rate=y_test.mean()
    no_positives=y_pred.sum()

    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))

    return accuracy,precision,f1,recall,base_rate,no_positives

def scaled_logistic_regression(X_train,X_validate,X_test,y_train,y_validate,y_test):
    # Scaled Logistic Regression
    # #for feature,coef in zip(X.columns,model.coef_[0]):
    # #   print(feature,coef)
    scaler =StandardScaler()
    X_train_scaled=scaler.fit_transform(X_train)
    X_validate_scaled=scaler.transform(X_validate)
    X_test_scaled=scaler.transform(X_test)
    
    model_scaled=LogisticRegression(max_iter=500000,class_weight="balanced")

    model_scaled.fit(X_train_scaled,y_train)

    probs_val=model_scaled.predict_proba(X_validate_scaled)[:,1]
    best_threshold,precision,recall,f1 =find_best_threshold(y_validate,probs_val,"f1")
    
    probs_test=model_scaled.predict_proba(X_test_scaled)[:,1]
    y_pred=(probs_test >best_threshold).astype(int)

    #y_pred=model_scaled.predict(X_test_scaled)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    recall=recall_score(y_test,y_pred)
    base_rate=y_test.mean()
    no_positives=y_pred.sum()
    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))

    return accuracy,precision,f1,recall,base_rate,no_positives

def run_random_forest(X_train,X_validate,X_test,y_train,y_validate,y_test):
    model= RandomForestClassifier(n_estimators=300,random_state=42,max_depth=5,
                    class_weight="balanced",n_jobs=-1,min_samples_leaf=30,max_features="sqrt")
    model.fit(X_train,y_train)

    probs_val=model.predict_proba(X_validate)[:,1]
    best_threshold,precision,recall,f1 =find_best_threshold(y_validate,probs_val,"f1")

    probs_test=model.predict_proba(X_test)[:,1]
    y_pred=(probs_test >best_threshold).astype(int)
    

    #y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    recall=recall_score(y_test,y_pred)
    base_rate=y_test.mean()
    no_positives=y_pred.sum()
    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))
    
    test_pred=model.predict(X_test)
    #print("Test Accuracy :",accuracy_score(y_test,test_pred))
    probs=model.predict_proba(X_test)[:,1]
    #print("min :" , probs.min() ,"max: ", probs.max() ,"mean :", probs.mean())
    #print("Percentiles [10,25,50,75,90] :" ,np.percentile(probs,[10,25,50,75,90]))

    """ 
    train_pred=model.predict(X_train)
    print("Train Accuracy :",accuracy_score(y_train,train_pred))
    """

    


    return accuracy,precision,f1,recall,base_rate,no_positives

def train_xgbc(X_train,X_validate,X_test,y_train,y_validate,y_test):
    neg=(y_train == 0).sum()
    pos=(y_train == 1).sum()
    scale_pos_weight= neg /pos if pos > 0 else 1
    
    model=XGBClassifier(n_estimators=300,learning_rate=0.05,subsample=0.8,
                        colsample_bytree=0.8,min_child_weight=1,
                        scale_pos_weight=scale_pos_weight,
                        gamma=0,reg_alpha=0,reg_lambda=1,
                        objective="binary:logistic",tree_method="hist",
                        n_jobs=-1,
                        max_depth=6,random_state=42,eval_metric="logloss")
    #Train Model

    model.fit(X_train,y_train)
    #Proba creates index of array for a row , in this case array index 0 has proba of being 0 , and
    #array index 1 has probability 1 . So we want probability of being 1 so [:,1]
    probs_val=model.predict_proba(X_validate)[:,1]
    best_threshold,precision,recall,f1 =find_best_threshold(y_validate,probs_val,"precision")
    print("Precision:" ,precision)
    #Prediction based on best threshold
    probs_test=model.predict_proba(X_test)[:,1]
    y_pred=(probs_test >best_threshold).astype(int)

    #Normal prediction
    #y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    recall=recall_score(y_test,y_pred)
    base_rate=y_test.mean()
    no_positives=y_pred.sum()
        #confusion_matrix(y_test,predictions)
        #print(classification_report(y_test,predictions))

    feature_importance=dict(zip(X_train.columns,model.feature_importances_))
    
    return accuracy,precision,f1,recall,base_rate,no_positives,feature_importance
    


