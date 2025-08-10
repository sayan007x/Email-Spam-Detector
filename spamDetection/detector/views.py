from django.shortcuts import render

# Create your views here.

import pandas as pd #to handel our dataset

from sklearn.feature_extraction.text import CountVectorizer #for converting text data into numerical data

from sklearn.model_selection import train_test_split #to split data

from sklearn.naive_bayes import MultinomialNB #to train our model

from sklearn.metrics import accuracy_score #to check accuracy of our model

from .forms import MessageFrom

dataset = pd.read_csv('S:/projects/Spam Deletector/emails.csv')

vectorizer =CountVectorizer()
x= vectorizer.fit_transform(dataset['text'])

x_train, x_test, y_train, y_test = train_test_split(x, dataset['spam'], test_size=0.2)

model=MultinomialNB()
model.fit(x_train, y_train)

#Function to predict a massage is spam or not

def predictMessage(message):
  messageVector = vectorizer.transform([message])
  prediction = model.predict(messageVector)
  return 'Spam' if prediction[0] == 1 else 'Ham'


def Home(request):
  result =None
  if request.method == 'POST':
    form = MessageFrom(request.POST)
    if form.is_valid():
      message = form.cleaned_data['text']
      result = predictMessage(message)

    else:
      form = MessageFrom()


    return render (request, 'home.html',{'form': form, 'result':result})    