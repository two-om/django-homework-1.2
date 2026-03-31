from django.shortcuts import render


DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },

}

def recipe(request, dish):
    recipe_original = DATA.get(dish)

    if not recipe_original:
        context = {'recipe': {}}
        return render(request, 'calculator/index.html', context)
    try:
        servings = int(request.GET.get('servings', 1))
        if servings < 1:
            servings = 1

    except ValueError:
        servings = 1

    scaled_recipe = {
        ingridient: quantity * servings
        for ingridient, quantity in recipe_original.items()
    }

    context = {'recipe': scaled_recipe}
    return render(request, 'calculator/index.html', context)







