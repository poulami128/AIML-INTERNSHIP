from docx import Document
from sklearn.feature_extraction.text import TfidfVectorizer


def read_docx(file):
    doc = Document(file)
    text = []
    for para in doc.paragraphs:
        text.append(para.text)
    return " ".join(text)


files = ["doc1.docx", "doc2.docx", "doc3.docx", "doc4.docx", "doc5.docx"]

documents = []
for file in files:
    documents.append(read_docx(file))

vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(documents)

words = vectorizer.get_feature_names_out()

for i, doc in enumerate(X.toarray()):
    print(f"\n========== Document {i+1} ==========")
    
    word_scores = list(zip(words, doc))
    sorted_words = sorted(word_scores, key=lambda x: x[1], reverse=True)
    
    for word, score in sorted_words[:5]:
        if score > 0:
            print(word, ":", round(score, 3))
import os
print("Current Folder:", os.getcwd())
print("Files here:", os.listdir())