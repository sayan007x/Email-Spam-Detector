from django import forms

class MessageFrom(forms.Form):
    text = forms.CharField(widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder':'Enter your Message here...'}))
