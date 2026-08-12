from django.urls import path
from . import views

urlpatterns = [
    path('add/', views.add_package, name='add_package'),
    path('packages/', views.package_list, name='package_list'),
    path('edit/<int:id>/', views.edit_package, name='edit_package'),
    path('delete/<int:id>/', views.delete_package, name='delete_package'),
]