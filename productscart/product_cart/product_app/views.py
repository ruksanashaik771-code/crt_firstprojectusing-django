from django.shortcuts import render, get_object_or_404
from .models import Product,Cart
from django.http import HttpResponse

# Create your views here.

def add_product(request):
    """
    This function take the data from client and return and save the data to database
    :param request: data of the product from the form
    :return: a message with status
    """
    if request.method=='POST':
        product_name=request.POST.get('product_name')
        product_description=request.POST.get('product_description')
        product_price=request.POST.get('product_price')
        product_quantity=request.POST.get('product_quantity')
        obj=Product.objects.create(
                     product_name=product_name,
                     product_description=product_description,
                     product_price=product_price,
                     product_quantity=product_quantity)
        return render(request,"success.html",{"message":'Added Product Successfully'})
    return render(request, 'product_form.html')

def view_all_product(request):
    """
    This function will return the list of all the products
    :param request: No params
    :return: List of all products
    """

    data=Product.objects.all().values()
    print(list(data))
    return render(request,"product_list.html",{"product_data":list(data)})


def delete_by_id(request, product_id):
    """
    This function will delete the product by id from the database
    :param request:
    :param: id of the product you want to delete
    :return:
    """
    if request.method=='POST':
        data=Product.objects.get(product_id=product_id)
        data.delete()
        return render(request,"delete.html",{"message":'Deleted Successfully'})
    return render(request,"product_list.html")

def add_to_cart(request,product_id):
    """
    This function take the data from client and return and save the data to database
    :param request: id
    :param product_id: product id
    :return: it will return a message
    """
    product = get_object_or_404(Product, product_id=product_id)

    Cart.objects.create(
        p_id=product.product_id,
        product_price=product.product_price,
    )

    return render(request, "success.html", {
        "message": "Product Added To Cart Successfully"
    })

def delete_from_cart(request, product_id):
    product = get_object_or_404(Product, product_id=product_id)

    Cart.objects.filter(
        p_id=product.product_id,
    ).delete()
    return render(request,"Delete.html",{"message":'Deleted Successfully'})