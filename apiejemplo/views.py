from rest_framework import viewsets
from .serializer import PostulanteSerializer
from .models import Postulante


class PostulanteViewSet(viewsets.ModelViewSet):
    queryset = Postulante.objects.all()
    serializer_class = PostulanteSerializer

# Create your views here.
