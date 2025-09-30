from django.shortcuts import render, redirect
from .models import Customer, Product, Order
from dashboard import models
from django.contrib.auth import authenticate, login, logout
from .models import Order, Product
from django.contrib.auth.models import User
from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from .models import Client

@staff_member_required
def client_list(request):
    clients = Client.objects.select_related("user").all().order_by("-created_at")
    return render(request, "dashboard/admin_clients.html", {"clients": clients})


# def index(request):
#     return render(request, "index.html")

# def element_page(request):
#     return render(request, "element.html")

# def widget_page(request):
#     return render(request, "widget.html")

# def form_page(request):
#     return render(request, "form.html")

# def table_page(request):
#     return render(request, "table.html")

# def chart_page(request):
#     return render(request, "chart.html")

# def signin_page(request):
#     return render(request, "signin.html")

# def signup_page(request):
#     return render(request, "signup.html")

# def blank_page(request):
#     return render(request, "blank.html")

# def error_404_page(request, exception=None):
#     return render(request, "404.html")

def index(request):
    orders = Order.objects.all().count()
    products = Product.objects.all().count()
    return render(request, "index.html", {
        "orders": orders,
        "products": products
    })

def table(request):
    orders = Order.objects.all()
    return render(request, "table.html", {"orders": orders})

def chart(request):
    return render(request, "chart.html")

def form_page(request):
    return render(request, "form.html")

def signin(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect("index")
    return render(request, "signin.html")

def signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = User.objects.create_user(username=username, password=password)
        return redirect("signin")
    return render(request, "signup.html")

def logout_view(request):
    logout(request)
    return redirect("signin")

def page404(request, exception=None):
    return render(request, "404.html", status=404)

def index(request):
    total_sales = sum(o.total for o in Order.objects.all())
    total_orders = Order.objects.count()
    total_customers = Customer.objects.count()
    context = {
        "total_sales": total_sales,
        "total_orders": total_orders,
        "total_customers": total_customers,
    }
    return render(request, "index.html", context)

def table(request):
    products = Product.objects.all()
    return render(request, "table.html", {"products": products})

def chart(request):
    sales = Order.objects.values("created_at__month").annotate(total=models.Sum("total"))
    return render(request, "chart.html", {"sales": sales})

def signin(request):
    return render(request, "signin.html")

def signup(request):
    return render(request, "signup.html")

def form(request):
    return render(request, "form.html")

def widget(request):
    return render(request, "widget.html")

def typography(request):
    return render(request, "typography.html")

def element(request):
    return render(request, "element.html")

def button(request):
    return render(request, "button.html")

def blank(request):
    return render(request, "blank.html")

def error_404(request, exception):
    return render(request, "404.html")
