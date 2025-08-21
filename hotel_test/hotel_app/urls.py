from tkinter.font import names
from venv import create

from rest_framework.routers import DefaultRouter
from django.urls import path, include
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework import permissions
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenBlacklistView
)
from .views import (HotelListAPIView, HotelDetailAPIView,
                    RoomListAPIView, RoomDetailAPIView, ReviewViewSet,
                    ServiceViewSet, CountryViewSet, CityViewSet,
                    UserProfileViewSet, RegisterView, LogoutView,
                    FavoriteViewSet, FavoriteItemViewSet, HotelImageViewSet,
                    RoomImageViewSet, BookingViewSet, HotelCreateAPIView, BookingCreateAPIView, BookingCancelAPIView)


router = DefaultRouter()
router.register(r'reviews', ReviewViewSet)
router.register(r'services', ServiceViewSet)
router.register(r'countries', CountryViewSet)
router.register(r'cities', CityViewSet)
router.register(r'users', UserProfileViewSet)
router.register(r'hotel-images', HotelImageViewSet)
router.register(r'room-images', RoomImageViewSet)
router.register(r'bookings', BookingViewSet)






schema_view = get_schema_view(
    openapi.Info(
        title="Hotel API",
        default_version='v1',
        description="API документация для Hotel",
        terms_of_service="https://www.example.com/terms/",
        contact=openapi.Contact(email="contact@example.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path('docs/', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
    path('', include(router.urls)),
    path('hotels/', HotelListAPIView.as_view(), name = 'hotel_list'),
    path('hotels/<int:pk>/', HotelDetailAPIView.as_view(), name = 'hotel_detail'),
    path('rooms/', RoomListAPIView.as_view(), name = 'room_list'),
    path('rooms/<int:pk>/', RoomDetailAPIView.as_view(), name = 'room_detail'),
    path('favorite/', FavoriteViewSet.as_view({'get': 'list', 'post': 'create'}), name='favorite'),
    path('favorite_items/', FavoriteItemViewSet.as_view({'get': 'list', 'post': 'create'}), name='favourite_items'),
    path('hotels/create', HotelCreateAPIView.as_view(), name='hotel_create'),
    path('bookings/create', BookingCreateAPIView.as_view(), name='booking_create'),
    path('<int:pk>/cancel/', BookingCancelAPIView.as_view(), name='booking_cancel'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),

]
