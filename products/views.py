from django.shortcuts import render, get_object_or_404
from .models import Product


def home(request):
    query = request.GET.get("q")

    products = Product.objects.all()

    if query:
        products = products.filter(name__icontains=query)

    return render(request, "home.html", {
        "products": products
    })
def product_detail(request, id):
    """Render detail page for a single product."""
    product = get_object_or_404(Product, id=id)
    return render(request, 'product_detail.html', {'product': product})
