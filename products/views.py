from django.http import JsonResponse
from django.shortcuts import render
from .models import Product
from django.core.paginator import Paginator


def home(request):
    return render(request, 'index.html')


def product_list(request):
    products = Product.objects.all()

  
    search = request.GET.get('search')
    category = request.GET.get('category')
    sort = request.GET.get('sort')


    try:
        page = int(request.GET.get('page', 1))
    except:
        page = 1

    
    if search:
        products = products.filter(name__icontains=search)


    if category:
        products = products.filter(category__iexact=category)

  
    if sort == 'asc':
        products = products.order_by('price')
    elif sort == 'desc':
        products = products.order_by('-price')
    elif sort not in [None, '', 'asc', 'desc']:
        return JsonResponse({"error": "Invalid sort value"}, status=400)

    paginator = Paginator(products, 3)
    page_obj = paginator.get_page(page)

    product_data = []
    for p in page_obj:
        product_data.append({
            "id": p.id,
            "name": p.name,
            "category": p.category,
            "price": p.price,
            "image": p.image.url if p.image else None 
        })

    return JsonResponse({
        "products": product_data,
        "total": paginator.count,
        "page": page_obj.number,
    })