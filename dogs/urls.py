from django.urls import path
from rest_framework.routers import SimpleRouter

from dogs.views import DogsViewSet, BreedDeleteAPIView, BreedListAPIView, BreedCreateAPIView, BreedRetrieveAPIView, \
    BreedUpdateAPIView
from dogs.apps import DogsConfig

app_name = DogsConfig.name

router = SimpleRouter()
router.register('', DogsViewSet)

urlpatterns = [
    path('breeds/', BreedListAPIView.as_view(), name='breeds_list'),
    path('breeds/create/', BreedCreateAPIView.as_view(), name='breeds_create'),
    path('breeds/<int:pk>/', BreedRetrieveAPIView.as_view(), name='breeds_retrieve'),
    path('breeds/<int:pk>/delete/', BreedDeleteAPIView.as_view(), name='breeds_delete'),
    path('breeds/<int:pk>/update/', BreedUpdateAPIView.as_view(), name='breeds_update'),
] + router.urls