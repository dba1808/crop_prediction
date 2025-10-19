from django.shortcuts import render
import os
import pickle
from django.conf import settings

def home(request):
    # load pretrained model (place 'dtcmodel.pkl' at the Django project BASE_DIR)
    model_path = os.path.join(settings.BASE_DIR, 'dtcmodel.pkl')
    with open(model_path, 'rb') as f:
        model = pickle.load(f)

    if request.method == 'POST':
        # read form inputs
        temperature = request.POST.get('temperature')
        humidity = request.POST.get('humidity')
        ph = request.POST.get('ph')
        water = request.POST.get('water')
        season = request.POST.get('season')

        try:
            # convert form inputs to numeric types and shape as a 2D array for prediction
            features = [[float(temperature), float(humidity), float(ph), float(water), float(season)]]
        except (TypeError, ValueError):
            # invalid input; return the form with an error message
            return render(request, 'home.html', {'error': 'Invalid input values'})

        model_pred = model.predict(features)
        print(model_pred)
        print(f"Temperature: {temperature}, Humidity: {humidity}, pH: {ph}, Water: {water}")
        print(f"Season: {season}")

        # pass prediction to template (use model_pred[0] if single output)
        return render(request, 'home.html', {'prediction': model_pred[0]})
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')
