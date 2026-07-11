from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import CheckoutForm
from .models import Order
from cart.models import Cart

@login_required
def checkout(request):

    cart_items = Cart.objects.filter(user=request.user)

    if not cart_items.exists():
        return redirect("cart")

    total = 0

    for item in cart_items:
        total += item.product.price * item.quantity

    if request.method == "POST":

        form = CheckoutForm(request.POST)

        if form.is_valid():

            Order.objects.create(
                user=request.user,
                shipping_address=form.cleaned_data["shipping_address"],
                total_price=total,
            )

            cart_items.delete()

            return redirect("my_orders")

    else:
        form = CheckoutForm()

    return render(request, "checkout.html", {
        "form": form,
        "total": total,
    })


@login_required
def my_orders(request):

    orders = Order.objects.filter(user=request.user)

    return render(request, "my_orders.html", {
        "orders": orders
    })