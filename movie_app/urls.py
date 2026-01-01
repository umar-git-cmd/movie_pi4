from django.urls import path, include
from rest_framework.routers import SimpleRouter
from rest_framework_simplejwt.views import TokenRefreshView
from .views import *

router = SimpleRouter()
router.register(r'favorite', FavoriteViewSet, basename='favorite')
router.register(r'favorItem', FavorItemViewSet, basename='favoritem')

urlpatterns = [
    path('', include(router.urls)),
    path('category/', CategoryListAPIViewSet.as_view(), name='category_list'),
    path('category/<int:pk>/', CategoryDetailAPIViewSet.as_view(), name='category_detail'),
    path('genre/', GenreAPIViewSet.as_view(), name='genre_list'),
    path('genre/<int:pk>/', GenreDetailAPIViewSet.as_view(), name='genre_detail'),
    path('movie/', MovieListAPIViewSet.as_view(), name='movie_list'),
    path('movie/<int:pk>/', MovieDetailAPIViewSet.as_view(), name='movie_detail'),
    path('movie_genre/', GenreListAPIViewSet.as_view(), name='movie_genre_list'),
    path('country/', CountryListAPIViewSet.as_view(), name='country_list'),
    path('country/<int:pk>/', CountryDetailAPIViewSet.as_view(), name='country_detail'),
    path('director/', DirectorListAPIViewSet.as_view(), name='director_list'),
    path('director/<int:pk>/', DirectorDetailAPIViewSet.as_view(), name='director_detail'),
    path('actor/', ActorListAPIViewSet.as_view(), name='actor_list'),
    path('actor/<int:pk>/', ActorDetailAPIViewSet.as_view(), name='actor_detail'),
    path('user/', UserProfileListAPIViewSet.as_view(), name='user_list'),
    path('user/<int:pk>/', UserProfileDetailAPIViewSet.as_view(), name='user_detail'),
    path('rating/<int:pk>/', RatingCreateAPIViewSet.as_view(), name='rating_list'),
    path('reviews/', ReviewCreateAPIViewSet.as_view(), name='review_create'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(), name='login'),
]