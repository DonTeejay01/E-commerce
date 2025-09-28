from django.shortcuts import render, redirect
from django.http import HttpResponse  
from .models import e_commerceModel, orderModel, electronicsModel, kitchenappliancesModel, clothingModel, groceriesModel
# Create your views here.


def loginpage(request):
    data = request.GET
    # id = data['id']
    message = data.get('message', '') 
    return render(request, "login.html", { "message": message } )


def admin(request):
    data = request.GET
    # id = data['id']
    message = data.get('message', '') 
    return render(request, "admin.html", { "message": message } )


def home(request):
    data = request.GET
    records= e_commerceModel.objects.all()

    return render(request, "home.html", {"records": records })


def about(request):
    # data = request.GET
    # records= e_commerceModel.objects.all()
    return render(request, "about.html")

def contact(request):
    # data = request.GET
    # records= e_commerceModel.objects.all()
    return render(request, "contact.html")    

def product(request):
    try:
        data = request.GET
        id = data['id']
        record= e_commerceModel.objects.get(product_id=id)
        return render(request, "product.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/product/?message=' + message)

def product_electronics(request):
    try:
        data = request.GET
        id = data['id']
        record= electronicsModel.objects.get(product_id=id)
        return render(request, "product_electronics.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/product_electronics/?message=' + message)

def product_kitchen(request):
    try:
        data = request.GET
        id = data['id']
        record= kitchenappliancesModel.objects.get(product_id=id)
        return render(request, "product_kitchen_appliances.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/product_kitchen_appliances/?message=' + message)
def product_clothing(request):
    try:
        data = request.GET
        id = data['id']
        record= clothingModel.objects.get(product_id=id)
        return render(request, "product_clothing.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/product_clothing/?message=' + message)
def product_groceries(request):
    try:
        data = request.GET
        id = data['id']
        record= groceriesModel.objects.get(product_id=id)
        return render(request, "product_groceries.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/product_groceries/?message=' + message)


def electronics(request):
    data = request.GET
    records= electronicsModel.objects.all()
    return render(request, "electronics.html", {"records": records })

def kitchenappliances(request):
    data = request.GET
    records= kitchenappliancesModel.objects.all()
    return render(request, "kitchen_appliances.html", {"records": records })

def clothing(request):
    data = request.GET
    records= clothingModel.objects.all()
    return render(request, "clothing.html", {"records": records })

def groceries(request):
    data = request.GET
    records= groceriesModel.objects.all()
    return render(request, "groceries.html", {"records": records })


def adminimg(request):
    data = request.GET
    id = data['id']
    message = data.get('message', '')
    return render(request, "admin_productIMG.html", {"id": id, "message": message } )

def adminrecords(request):
    data = request.GET
    message = data.get('message', '')
    records= e_commerceModel.objects.all()
    # records= electronicsModel.objects.all()
    # records= kitchenappliancesModel.objects.all()
    # records= clothingModel.objects.all()
    # records= groceriesModel.objects.all()
    return render(request, "admin_records.html", {"records": records, "message": message })

def adminprofile(request):
    try:
        data = request.GET
        id = data['id']
        record= e_commerceModel.objects.get(product_id=id)
        # record= electronicsModel.objects.get(product_id=id)
        # record= kitchenappliancesModel.objects.get(product_id=id)
        # record= clothingModel.objects.get(product_id=id)
        # record= groceriesModel.objects.get(product_id=id)
        return render(request, "admin_product_profile.html", {"profile": record })

    except:
        message = "record no longer exist for the selected id"
        return redirect('/adminrecords/?message=' + message)

def adminupdate(request):
    data = request.GET
    id = data['id']
    message = data.get('message', '')
    record= e_commerceModel.objects.get(product_id=id)
    return render(request, 'admin_update.html', {"profile": record, "message": message })

def orders(request):
    data = request.GET
    id = data['id']
    message = data.get('message', '')
    record= e_commerceModel.objects.get(product_id=id)
    # record= electronicsModel.objects.get(product_id=id)
    return render(request, 'orders.html', {"profile": record, "message": message })


def delete(request):

    try:
        data = request.GET
        id = data['id']
        message = "Record has been deleted successfully"
        record= e_commerceModel.objects.get(product_id=id)
        record.delete()
        return redirect('/adminrecords/?message=' + message)

    except:
        message = "Record can not be deleted presently, please try again"
        return redirect('/adminrecords/?message=' + message)
