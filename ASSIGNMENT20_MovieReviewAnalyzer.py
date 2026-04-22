from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

reviews = [
    "This movie is amazing",
    "I love this film",
    "Fantastic acting and great story",
    "This is a good movie",
    "Awesome and wonderful experience",
    "Worst movie ever",
    "I hate this film",
    "Very boring and bad movie",
    "Terrible experience",
    "Not good at all",
    "Not great movie",
    "I do not like this movie"
]

labels = [1,1,1,1,1,0,0,0,0,0,0,0]

vectorizer = TfidfVectorizer(ngram_range=(1,2))
X = vectorizer.fit_transform(reviews)

model = LogisticRegression(class_weight='balanced')
model.fit(X, labels)

test_reviews = [
    "This movie is awesome",
    "Very bad and boring movie",
    "I love the acting",
    "Worst experience",
    "It was okay but not great"
]

test_X = vectorizer.transform(test_reviews)

predictions = model.predict(test_X)

for review, pred in zip(test_reviews, predictions):
    sentiment = "Positive " if pred == 1 else "Negative "
    print(review, "->", sentiment)