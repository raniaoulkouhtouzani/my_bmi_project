from django.shortcuts import render

def bmi_berekenaar(request):
    bmi = None
    classificatie = None
    if request.method == 'POST':
        gewicht = float(request.POST.get('gewicht'))
        lengte = float(request.POST.get('lengte'))
        bmi = round(gewicht / (lengte ** 2), 2)
        
        if bmi < 18.5:
            classificatie = "Ondergewicht"
        elif bmi < 25:
            classificatie = "Normaal gewicht"
        elif bmi < 30:
            classificatie = "Overgewicht"
        else:
            classificatie = "Obesitas"

    # Let op het pad: 'bmi_app/index.html'
    return render(request, 'index.html', {
        'bmi': bmi, 
        'classificatie': classificatie
    })