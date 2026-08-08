# Main entry point of ourproject
import pickle
from flask import Flask, render_template, request
import nltk
from nltk.corpus import stopwords
from nltk.stem.porter import PorterStemmer
import string

#Flask app - starting part of our api

app = Flask(__name__)

nltk.download('punkt_tab')
nltk.download('stopwords')

ps = PorterStemmer()

def transform_text(text):
    text = text.lower() #Lowercasing
    text = nltk.word_tokenize(text)

    y=[]

    for i in text:
        if i.isalnum(): #check if alphanumeric (a-z)
            y.append(i)

    text = y[:]

    y.clear()

    for i in text:
        # removing stopwords/filler words like, "the,they,are,you, . , !"
        if i not in stopwords.words('english') and i not in string.punctuation:
            y.append(i)

        text = y[:]
        y.clear()

        for i in text:
            y.append(ps.stem(i)) #Stemming
        
    return " ".join(y) # preprocessed text

def predict_spam(message):

    # Preprocess the message
    transformed_sms = transform_text(message)

    # Vectorized the processed message
    vector_input = tfidf.transform([transformed_sms])

    # Predict using ML model
    result = model.predict(vector_input)[0]

    return result

@app.route('/') #homepage
def home():
    return render_template('index.html')

@app.route('/predict', methods = ['POST']) #Predict route
def predict():
    if request.method == 'POST':
        input_sms = request.form['message']
        result = predict_spam(input_sms)
        return render_template('index.html',result=result)

if __name__ == '__main__':
    tfidf = pickle.load(open('vectorizer.pkl', 'rb'))
    model = pickle.load(open('model.pkl', 'rb'))
    app.run(host='0.0.0.0')

#localhost ip address = 0.0.0.0:5000