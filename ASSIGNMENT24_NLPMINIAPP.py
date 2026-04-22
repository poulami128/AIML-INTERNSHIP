from sklearn.feature_extraction.text import TfidfVectorizer

print("Keyword Extractor (Type 'exit' to stop)\n")

while True:
    text = input("Enter text: ")
    
    if text.lower() == "exit":
        print("Goodbye!")
        break
    
    documents = [text]
    
    vectorizer = TfidfVectorizer(stop_words='english')
    X = vectorizer.fit_transform(documents)
    
    words = vectorizer.get_feature_names_out()
    scores = X.toarray()[0]
    
    word_scores = list(zip(words, scores))
    sorted_words = sorted(word_scores, key=lambda x: x[1], reverse=True)
    
    print("\nTop Keywords:\n")
    
    for word, score in sorted_words[:5]:
        print(word, ":", round(score, 3))
    
    print("\n------------------------\n")