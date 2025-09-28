from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import e_commerceModel, loginModel, orderModel, electronicsModel, kitchenappliancesModel, clothingModel, groceriesModel
from django.core.files.storage import default_storage
import random

def uploadproduct(request):
    try:
        if request.method == "POST":
            form = request.POST
            saveData = e_commerceModel.objects.create(
            Description = form['Description'],
            price = form['price'],
            product_name = form['product_name'],
            category_name = form['category_name'],
            category_id = 101
            )
            # saveData = electronicsModel.objects.create(
            # Description = form['Description'],
            # price = form['price'],
            # product_name = form['product_name'],
            # )
            # saveData = kitchenappliancesModel.objects.create(
            # Description = form['Description'],
            # price = form['price'],
            # product_name = form['product_name'],
            # )
            # saveData = clothingModel.objects.create(
            # Description = form['Description'],
            # price = form['price'],
            # product_name = form['product_name'],
            # )
            # saveData = groceriesModel.objects.create(
            # Description = form['Description'],
            # price = form['price'],
            # product_name = form['product_name'],
            # )
            message = "Success"
            return redirect('/adminrecords/', {"message": message })
            
        else:
            message = "INVALID request"
            return render(request, "admin.html", {"message": message })
    except Exception as error:
        message = "something went wrong, please try again. Error: "
        print(error)
        return render(request, "admin.html", {"message": message })


def uploadproductimg(request):
    try:
        if request.method == "POST":
            uploadedfile = request.FILES["image_url"]
            form = request.POST
            id = form['id']
            # print(uploadedfile)
            location= "products/"
            getextension = uploadedfile.name.split('.')
            randomname = str(random.randint(1, 999999999999))
            filename = randomname+"."+getextension[1]
            default_storage.save(location+filename, uploadedfile)
            getlocation = default_storage.url(location+filename)
            record = e_commerceModel.objects.get(product_id=id)
            record.image_url = getlocation
            record.save()
            message = "success "
            return render(request, "admin.html", {"message": message })


    except Exception as error:
        message = "something went wrong, please try again. Error: "+str(error)
        return redirect('/adminimg/?id=' + str(id) + '&message=' + message)

def updateproduct(request):
    try:
        id = 0
        if request.method == "POST":
            form = request.POST
            id = form['id']
            record = e_commerceModel.objects.get(product_id=id)
            record.product_name = form['product_name']
            record.price = form['price']
            record.Description = form['Description']
            record.save()
            message = "profile updated successfully"
            return redirect('/adminrecords/?id=' + str(id) + '&message=' + message)

        else:
            message = "INVALID request"
            return redirect('/adminupdate/?message=' + message)
    except Exception as error:
        message = "something went wrong, please try again. Error: "+str(error)
        return redirect('/adminupdate/?message=' + message)

def login(request):
    try:
        if request.method == "POST":
            form = request.POST
            id = 5
            username = form['email']  # Correct assignment without trailing comma
            password = form['password']  # Correct assignment without trailing comma

            print(username)
            print(password)

            try:
                record = loginModel.objects.get(email=username, password=password)
                if record.email == username:
                    message = "login successful"
                    request.session['surname'] = record.surname
                    return redirect('/home/?id=' + str(id) + '&message=' + message)
                else:
                    message = "INVALID username or password"
                    return redirect('/loginpage/?message=' + message)
            except loginModel.DoesNotExist:
                message = "model does not exist"
                return redirect('/loginpage/?message=' + message)
        else:
            message = "INVALID request"
            return redirect('/loginpage/?message=' + message)
    except Exception as error:
        message = "something went wrong, please try again. Error: " + str(error)
        print(message)
        return redirect('/loginpage/?message=' + message)


def submitorder(request):
    try:
        if request.method == "POST":
            form = request.POST
            saveData = orderModel.objects.create(
            product_name = form['product_name'],
            price = form['price'],
            )
            # alert("message")
            message = "Order made successfully"
            return HttpResponse("Order made successfully")
            # return redirect('/product/?id=' + str(id) + '&message=' + message)
            # return redirect('/home/', {"message": message })
            # return redirect('/home/?message=' + message)

        else:
            message = "Order request could not be completed"
            # return HttpResponse("Order request could not be completed")
            # return render(request, "home.html", {"message": message })
            return redirect('/product/?message=' + message)
    except Exception as error:
        message = "something went wrong, please try again. Error: "+ str(error)
        # return HttpResponse("something went wrong, please try again"+str(error))
        # return render(request, "home.html", {"message": message })
        return redirect('/product/?message=' + message)

    #    else:
    #         return HttpResponse("INVALID request")
    # except Exception as error:
    #     return HttpResponse("Something went wrong request"+str(error))

# def submitorder(request):
#     if request.method == 'POST':
#         form = request.POST
#         if form.is_valid():
#             form.save()
#             return redirect('success_page')  # Redirect to a success page
#     else:
#         form = OrderForm()
#         return render(request, 'upload_order.html', {'form': form})     