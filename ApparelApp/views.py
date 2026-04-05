from decimal import Decimal
from pathlib import Path

from django.conf import settings
from django.shortcuts import render
from django.utils import timezone

from .models import AddProduct as Product
from .models import CustomerOrder, Feedback as FeedbackEntry, Register as UserRegister


def _get_username(request):
    return request.session.get("username", "")


def _get_cart(request):
    return request.session.setdefault("cart", [])


def _set_cart(request, cart):
    request.session["cart"] = cart
    request.session.modified = True


def _catalogue_html(products):
    output = ""
    output += '<table border=1 align=center width=100%><tr><th>Product ID</th><th>Product Name</th><th>Product Type</th>'
    output += '<th>Product Style</th><th>Product Brand</th>'
    output += '<th>Cost</th><th>Description</th>'
    output += '<th>Image</th><th>Add To Cart</th><th>View Cart</th></tr>'
    for product in products:
        output += (
            "<tr>"
            f'<td><font size="" color="black">{product.productid}</td>'
            f'<td><font size="" color="black">{product.productname}</td>'
            f'<td><font size="" color="black">{product.product_type}</td>'
            f'<td><font size="" color="black">{product.product_style}</td>'
            f'<td><font size="" color="black">{product.product_brand}</td>'
            f'<td><font size="" color="black">{product.cost}</td>'
            f'<td><font size="" color="black">{product.description}</td>'
            f'<td><img src=/static/products/{product.image} width=200 height=200></img></td>'
            f'<td><a href=\'AddCart?pid={product.productid}\'><font size="" color="black">Click Here</a></td>'
            f'<td><a href=\'ViewCart?pid={product.productid}\'><font size="" color="black">Click Here</a></td>'
            "</tr>"
        )
    output += "</table><br><br/><br/>"
    return output


def _save_product_image(uploaded_file, product_id):
    suffix = Path(uploaded_file.name).suffix or ".png"
    filename = f"{product_id}{suffix}"
    products_dir = Path(settings.BASE_DIR) / "ApparelApp" / "static" / "products"
    products_dir.mkdir(parents=True, exist_ok=True)
    with open(products_dir / filename, "wb+") as destination:
        for chunk in uploaded_file.chunks():
            destination.write(chunk)
    return filename

def TrackOrder(request):
    username = _get_username(request)
    orders = CustomerOrder.objects.filter(purchaser_name=username).order_by("-purchase_date")
    output = ""
    output += '<table border=1 align=center width=100%><tr><th>Purchaser Name</th><th>Product ID</th><th>Order Date</th><th>Purchaser Details</th>'
    output += "<th>Product Details</th><th>Amount</th><th>Card No</th></tr>"
    for order in orders:
        output += (
            "<tr>"
            f'<td><font size="" color="black">{order.purchaser_name}</td>'
            f'<td><font size="" color="black">{order.product_id}</td>'
            f'<td><font size="" color="black">{order.purchase_date}</td>'
            f'<td><font size="" color="black">{order.purchaser_details}</td>'
            f'<td><font size="" color="black">{order.product_details}</td>'
            f'<td><font size="" color="black">{order.amount}</td>'
            f'<td><font size="" color="black">{order.card_no}</td></tr>'
        )
    output += "</table><br><br/>"
    return render(request, "ProductList.html", {"data": output})

def ViewFeedback(request):
    entries = FeedbackEntry.objects.all().order_by("-feedback_date")
    output = ""
    output += '<table border=1 align=center width=100%><tr><th><font size="3" color="black">Username</th><th><font size="3" color="black">Feedback</th><th><font size="3" color="black">Feedback Date</th></tr>'
    for entry in entries:
        output += (
            "<tr>"
            f'<td><font size="3" color="black">{entry.username}</td>'
            f'<td><font size="3" color="black">{entry.feedback}</td>'
            f'<td><font size="3" color="black">{entry.feedback_date}</td></tr>'
        )
    output += "</table><br><br/>"
    return render(request, "ViewOrders.html", {"data": output})

def FeedbackAction(request):
    FeedbackEntry.objects.create(
        username=_get_username(request),
        feedback=request.POST.get("t1", ""),
        feedback_date=timezone.now(),
    )
    return render(request, "Feedback.html", {"data": "Your feedback sent to admin for review"})
        
def Feedback(request):
    return render(request, "Feedback.html", {})

def index(request):
    return render(request, "index.html", {})

def Login(request):
    return render(request, "Login.html", {})

def AdminLogin(request):
    return render(request, "AdminLogin.html", {})

def Register(request):
    return render(request, "Register.html", {})

def AddProduct(request):
    return render(request, "AddProduct.html", {})

    
def ViewOrders(request):
    orders = CustomerOrder.objects.all().order_by("-purchase_date")
    output = ""
    output += '<table border=1 align=center width=100%><tr><th>Purchaser Name</th><th>Product ID</th><th>Order Date</th><th>Purchaser Details</th>'
    output += "<th>Product Details</th><th>Amount</th><th>Card No</th></tr>"
    for order in orders:
        output += (
            "<tr>"
            f'<td><font size="" color="black">{order.purchaser_name}</td>'
            f'<td><font size="" color="black">{order.product_id}</td>'
            f'<td><font size="" color="black">{order.purchase_date}</td>'
            f'<td><font size="" color="black">{order.purchaser_details}</td>'
            f'<td><font size="" color="black">{order.product_details}</td>'
            f'<td><font size="" color="black">{order.amount}</td>'
            f'<td><font size="" color="black">{order.card_no}</td></tr>'
        )
    output += "</table><br><br/>"
    return render(request, "ViewOrders.html", {"data": output})
        
    
def ItemSearch(request):
    return render(request, "ItemSearch.html", {})

def About(request):
    return render(request, "About.html", {})

def PaymentAction(request):
    username = _get_username(request)
    cart = _get_cart(request)
    if not username or not cart:
        return render(request, "UserScreen.html", {"data": "Your cart is empty"})

    user = UserRegister.objects.filter(username=username).first()
    products = list(Product.objects.filter(productid__in=cart))
    product_lookup = {str(product.productid): product for product in products}
    ordered_products = [product_lookup[pid] for pid in cart if pid in product_lookup]
    total_amount = sum((product.cost for product in ordered_products), Decimal("0.00"))

    CustomerOrder.objects.create(
        purchaser_name=username,
        product_id=", ".join(cart),
        purchase_date=timezone.now(),
        purchaser_details=f"Phone : {user.contact} Address : {user.address}" if user else "",
        product_details=", ".join(product.productname for product in ordered_products),
        amount=total_amount,
        card_no=request.POST.get("t2", ""),
        cvv_no=request.POST.get("t3", ""),
    )
    _set_cart(request, [])
    return render(request, "UserScreen.html", {"data": "Order Confirmed"})

def AddCart(request):
    cart = _get_cart(request)
    pid = request.GET.get("pid", "")
    if pid:
        cart.append(pid)
        _set_cart(request, cart)
    return render(request, "ProductList.html", {"data": _catalogue_html(Product.objects.all().order_by("productid"))})
        
def Checkout(request):
    cart = _get_cart(request)
    products = {str(product.productid): product for product in Product.objects.filter(productid__in=cart)}
    total = sum((products[pid].cost for pid in cart if pid in products), Decimal("0.00"))
    output = (
        '<tr><td><font size="3" color="black">Total&nbsp;Amount</b></td>'
        f'<td><input type="text" name="t1" size="25" value="{total}" readonly/></td></tr>'
    )
    return render(request, "Purchase.html", {"data1": output})

def ViewCart(request):
    cart = _get_cart(request)
    products = {str(product.productid): product for product in Product.objects.filter(productid__in=cart)}
    output = '<table border=1 align=center width=100%><tr><th>Product ID</th><th>Product Name</th><th>Cost</th><th>Removed Item</th></tr>'
    for pid in cart:
        product = products.get(pid)
        if not product:
            continue
        output += (
            "<tr>"
            f'<td><font size="" color="black">{pid}</td>'
            f'<td><font size="" color="black">{product.productname}</td>'
            f"<td>{product.cost}</td>"
            f'<td><a href=\'RemoveCart?pid={pid}\'><font size="" color="black">Click Here</a></td></tr>'
        )
    output += "</table><br><br/><center><a href='Checkout?pid=0'><font size=\"\" color=\"black\">Checkout</a><br><br/>"
    return render(request, "ProductList.html", {"data": output})
            
def RemoveCart(request):
    cart = _get_cart(request)
    pid = request.GET.get("pid", "")
    if pid in cart:
        cart.remove(pid)
        _set_cart(request, cart)
    return render(request, "ProductList.html", {"data": _catalogue_html(Product.objects.all().order_by("productid"))})

def SearchItemData(request):
    products = Product.objects.all().order_by("productid")
    types = request.POST.get("t1", "-")
    style = request.POST.get("t2", "-")
    brand = request.POST.get("t3", "-")
    if types != "-":
        products = products.filter(product_type=types)
    if style != "-":
        products = products.filter(product_style=style)
    if brand != "-":
        products = products.filter(product_brand=brand)
    return render(request, "ProductList.html", {"data": _catalogue_html(products)})

def AddProductData(request):
    myfile = request.FILES.get("t7")
    if not myfile:
        return render(request, "AddProduct.html", {"data": "Product image is required"})

    product = Product.objects.create(
        productname=request.POST.get("t1", ""),
        product_type=request.POST.get("t2", ""),
        product_style=request.POST.get("t3", ""),
        product_brand=request.POST.get("t4", ""),
        cost=Decimal(request.POST.get("t5", "0")),
        description=request.POST.get("t6", ""),
        image="",
    )
    product.image = _save_product_image(myfile, product.productid)
    product.save(update_fields=["image"])
    return render(request, "AddProduct.html", {"data": "Product Details Added"})
    
def Signup(request):
    username = request.POST.get("username", "")
    if UserRegister.objects.filter(username=username).exists():
        return render(request, "Register.html", {"data": "Username already exists"})

    UserRegister.objects.create(
        username=username,
        password=request.POST.get("password", ""),
        contact=request.POST.get("contact", ""),
        email=request.POST.get("email", ""),
        address=request.POST.get("address", ""),
    )
    return render(request, "Register.html", {"data": "Signup Process Completed"})
        
def UserLogin(request):
    username = request.POST.get("username", "")
    password = request.POST.get("password", "")
    if UserRegister.objects.filter(username=username, password=password).exists():
        request.session["username"] = username
        request.session.setdefault("cart", [])
        return render(request, "UserScreen.html", {"data": "welcome " + username})
    return render(request, "Login.html", {"data": "Invalid login details"})
        
        
def AdminLoginAction(request):
    username = request.POST.get("username", "")
    password = request.POST.get("password", "")
    if username == "admin" and password == "admin":
        request.session["username"] = username
        return render(request, "AdminScreen.html", {"data": "welcome " + username})
    return render(request, "AdminLogin.html", {"data": "Invalid login details"})


        
