"""
Sonora Tilton

IS 303-A04
Recipe Scaler

Input:
- required ingredients
- ask how many servings the current amounts make
- ask how many servings they want
- name of recipe
- ask what kind of measurements each ingredient is in

Process:
- collect_data: collects data such as ingredient name, measurement type, and amount, and adds to a dictionary
- calculate_scale_factor: calculate scale factor to multiply current measurement to reach desired serving size
- new_recipe: apply scale factor to all ingredients and print result

Output:
- scaled recipe

"""
import fractions


def collect_data():
    ingredients = []
    add_ingredient  = "yes"
    while add_ingredient == "yes":
        ingredient_name = input("What is the ingredient? ").lower()
        measurement_type = input("How is your ingredient measured? (ex: cups, tablespoons) ").lower()
        amount = None
        while amount == None:
            try:    
                amount = float(input("How much of the ingredient do you need in the original recipe? "))
            except ValueError:
                print("Please enter a number.")
        ingredients.append({"ingredient_name": ingredient_name, "measurement_type": measurement_type, "amount": amount})
        add_ingredient = input("Add another ingredient? yes/no ").lower().strip()
    return ingredients


def calculate_scale_factor(current_servings, goal_servings):
    return goal_servings/current_servings
def new_recipe(ingredients, scale, recipe):
    result = f"---{recipe}---\n"
    for ingredient in ingredients:
        new_amount = ingredient["amount"]*scale
        new_amount = fractions.Fraction(new_amount).limit_denominator(8)
        result += (f'{new_amount} {ingredient["measurement_type"]} of {ingredient["ingredient_name"]}')
    return result

recipe = input("What are you making today? ").title()
current_servings = int(input("How many servings does your recipe make currently? "))
goal_servings = int(input("How many servings would you like to make? "))
scale = calculate_scale_factor(current_servings, goal_servings)
ingredients = collect_data()
print(new_recipe(ingredients, scale, recipe))