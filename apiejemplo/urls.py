from django.urls import path, include
from rest_framework import routers
from apiejemplo import views
#from drf.urls import urlpatterns

router = routers.DefaultRouter()
router.register(r'postulante', views.PostulanteViewSet)

urlpatterns = [
    path('', include(router.urls))

]
