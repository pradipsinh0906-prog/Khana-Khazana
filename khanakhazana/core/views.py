from django.shortcuts import render
from core.models import MenuItem

def home(request):
    dishes = [
        {
            'name': 'Paneer Butter Masala',
            'desc': 'Creamy and rich, with a delightful blend of spices, perfect with naan or rice.',
            'img': 'core/images/popularpaneer.jpg'
        },
        {
            'name': 'Salmon Fish Curry',
            'desc': 'Succulent salmon in creamy, spiced curry with a perfect balance of flavors.',
            'img': 'core/images/popularsalmon.jpg'
        },
        {
            'name': 'Butter Chicken',
            'desc': 'A royal dish with a creamy, nutty gravy that offers a rich, unforgettable taste.',
            'img': 'core/images/popularchicken.jpg'
        }
    ]

    return render(request, 'core/home.html', {'dishes': dishes})

def menu(request):
    menu_items = MenuItem.objects.all()
    categories = {
        'sabji': menu_items.filter(category='sabji'),
        'roti': menu_items.filter(category='roti'),
        'dal': menu_items.filter(category='dal'),
        'rice': menu_items.filter(category='rice'),
    }
    return render(request, 'core/menu.html', {'categories': categories, 'menu_items': menu_items})

def tracking(request):
    return render(request, 'core/tracking.html')

def contact(request):
    return render(request, 'core/contact.html')

def reservation(request):
    return render(request, 'core/reservation.html')