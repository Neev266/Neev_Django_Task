from django.shortcuts import render
import requests
from .forms import DrinkSearchForm

# Create your views here.
def search_drink(request):
    form=DrinkSearchForm()
    drinks=[]
    if request.method == 'POST':
        form=DrinkSearchForm(request.POST)
        if form.is_valid():
            query=form.cleaned_data['query']
            name_url=f"https://www.thecocktaildb.com/api/json/v1/1/search.php?s={query}"
            response=requests.get(name_url)
            data=response.json()
            drinks=data.get('drinks',[])

            if not drinks:
                
                ingredient_url = f"https://www.thecocktaildb.com/api/json/v1/1/filter.php?i={query}"

                response=requests.get(ingredient_url)
                data=response.json()
                drinks=data.get('drinks',[])

    return render(request,'cocktails/search.html',{'form':form , 'drinks':drinks})


def drink_details(request,id):
    url=f"https://www.thecocktaildb.com/api/json/v1/1/lookup.php?i={id}"
    response=requests.get(url)
    data=response.json()
    drink=data['drinks'][0] if data['drinks'] else None

    ingredients = []
    for i in range(1,4):
        ingredient=drink.get(f"strIngredient{i}")
        measure=drink.get(f"strMeasure{i}")

        if ingredient:
            ingredients.append(f"{measure or ''}{ingredient}".strip())
    
    return render(request,'cocktails/details.html',{
        'drink':drink,
        'ingredients':ingredients
    })
