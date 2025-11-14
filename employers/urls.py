from rest_framework.routers import DefaultRouter
from.views import EmployerView
from django.urls import path , include


routes = DefaultRouter()

routes.register("employer" , EmployerView , basename="employer")

urlpatterns = [path("" , include(routes.urls))]

#urlpatterns = routes