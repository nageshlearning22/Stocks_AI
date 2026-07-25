from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score ,precision_score ,f1_score,confusion_matrix,classification_report
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
from xgboost import XGBClassifier

def run_logistic_regression(X_train,X_test,y_train,y_test):
    model=LogisticRegression(max_iter=500000)
    model.fit(X_train,y_train)
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))

    return accuracy,precision,f1

def scaled_logistic_regression(X_train,X_test,y_train,y_test):
    # Scaled Logistic Regression
    # #for feature,coef in zip(X.columns,model.coef_[0]):
    # #   print(feature,coef)
    scaler =StandardScaler()
    X_train_scaled=scaler.fit_transform(X_train)
    X_test_scaled=scaler.fit_transform(X_test)
    model_scaled=LogisticRegression(max_iter=500000)
    model_scaled.fit(X_train_scaled,y_train)
    pred_scaled=model_scaled.predict(X_test_scaled)
    accuracy=accuracy_score(y_test,pred_scaled)
    precision=precision_score(y_test,pred_scaled)
    f1=f1_score(y_test,pred_scaled)
    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))

    return accuracy,precision,f1

def run_random_forest(X_train,X_test,y_train,y_test):
    model= RandomForestClassifier(n_estimators=200,random_state=42,max_depth=10,
                    class_weight="balanced",n_jobs=-1,min_samples_leaf=5,max_features="sqrt")
    model.fit(X_train,y_train)
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
    #confusion_matrix(y_test,predictions)
    #print(classification_report(y_test,predictions))

    return accuracy,precision,f1

def train_xgbc(X_train,X_test,y_train,y_test):
    model=XGBClassifier(n_estimators=200,learning_rate=0.05,subsample=0.8,
                        colsample_bytree=0.8,min_child_weight=1,
                        gamma=0,reg_alpha=0,reg_lambda=1,
                        objective="binary:logistic",tree_method="hist",
                        n_jobs=-1,
                        max_depth=5,random_state=42,eval_metric="logloss")

    model.fit(X_train,y_train)
    y_pred=model.predict(X_test)
    accuracy=accuracy_score(y_test,y_pred)
    precision=precision_score(y_test,y_pred)
    f1=f1_score(y_test,y_pred)
        #confusion_matrix(y_test,predictions)
        #print(classification_report(y_test,predictions))
    
    return accuracy,precision,f1
    


