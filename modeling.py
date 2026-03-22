from sklearn.ensemble import RandomForestClassifier

def train_rf(X, y):
    model = RandomForestClassifier()
    model.fit(X, y)
    return model
