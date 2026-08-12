from django.shortcuts import render, redirect
from .models import Package
def home(request):
    return render(request, 'packages/home.html')
def add_package(request):
    if request.method == "POST":
        package_name = request.POST['package_name']
        destination = request.POST['destination']
        duration = request.POST['duration']
        price = request.POST['price']
        Package.objects.create(
            package_name=package_name,
            destination=destination,
            duration=duration,
            price=price
        )
        return redirect('/packages/')
    return render(request,'packages/add_package.html')
def package_list(request):
    packages = Package.objects.all()
    return render(request, 'packages/package_list.html',{'packages': packages})
def edit_package(request, id):
    package = Package.objects.get(id=id)
    if request.method=="POST":
        package.package_name = request.POST['package_name']
        package.destination = request.POST['destination']
        package.duration = request.POST['duration']
        package.price = request.POST['price']
        package.save()
        return redirect('/packages/')
    return render(request,'packages/edit_package.html',{'package':package})
def delete_package(request,id):
    package = Package.objects.get(id=id)
    package.delete()
    return redirect('/packages/')