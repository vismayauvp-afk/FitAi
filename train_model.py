from sklearn.tree import DecisionTreeClassifier
import pandas as pd
import pickle

# Example dataset
data = pd.DataFrame({
    'age':[18,25,30,22,35,28],
    'weight':[50,70,80,60,75,68],
    'height':[160,175,180,165,170,172],
    'goal':['Lose Weight','Build Muscle','Maintain Fitness','Lose Weight','Build Muscle','Maintain Fitness'],
    'plan':['Plan A','Plan B','Plan C','Plan D','Plan E','Plan F']
})

X = data[['age','weight','height']]
y = data['plan']

# Train model
model = DecisionTreeClassifier()
model.fit(X, y)

# Save model
pickle.dump(model, open('fitness_model.pkl','wb'))
print("Model trained and saved!")
