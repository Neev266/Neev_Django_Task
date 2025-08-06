from django import forms

class DrinkSearchForm(forms.Form):
    query=forms.CharField(max_length=100, label='Search by Name or Ingredient')
    
