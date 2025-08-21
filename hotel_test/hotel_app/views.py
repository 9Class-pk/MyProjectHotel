from rest_framework import viewsets, filters, generics
from django_filters.rest_framework import DjangoFilterBackend
from .models import Hotel, Room, Review, Service, Country, City, Amenities, RoomView, BathroomFeature
from .serializers import *
from .filters import HotelFilter, RoomFilter
from rest_framework import permissions, status
from rest_framework.permissions import AllowAny, IsAuthenticatedOrReadOnly, IsAuthenticated
from .permissions import IsOwnerOrReadOnly, CheckAuthorReview, CheckRole, IsOwner
from django.contrib.auth import get_user_model
from rest_framework.response import Response
from rest_framework .views import APIView


User = get_user_model()

class RegisterView(generics.CreateAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]


class LogoutView(APIView):
    def post(self, request, *args, **kwargs):
        try:
            refresh_token = request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist()
            return Response(status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response(status=status.HTTP_400_BAD_REQUEST)



class UserProfileViewSet(viewsets.ModelViewSet):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

    def get_queryset(self):
        return UserProfile.objects.filter(id=self.request.user.id)


class HotelListAPIView(generics.ListAPIView):
    queryset = Hotel.objects.select_related('country', 'city', 'owner').prefetch_related('service', 'hotel_images')
    serializer_class = HotelListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['country', 'city', 'hotel_stars' ]
    search_fields = ['hotel_name', 'description']
    ordering_fields = ['hotel_stars', 'hotel_name', 'price']
    filterset_class = HotelFilter
    permission_classes = [IsOwnerOrReadOnly]


class HotelDetailAPIView(generics.RetrieveAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelDetailSerializer
    permission_classes = [IsOwnerOrReadOnly]

class HotelImageViewSet(viewsets.ModelViewSet):
    queryset = HotelImage.objects.all()
    serializer_class = HotelImageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CountryViewSet(viewsets.ModelViewSet):
    queryset = Country.objects.all()
    serializer_class = CountrySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class CityViewSet(viewsets.ModelViewSet):
    queryset = City.objects.all()
    serializer_class = CitySerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all()
    serializer_class = ServiceSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class RoomListAPIView(generics.ListAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = RoomFilter


class RoomDetailAPIView(generics.RetrieveAPIView):
    queryset = Room.objects.all()
    serializer_class = RoomDetailSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]
    filter_backends = [DjangoFilterBackend]
    filterset_class = RoomFilter


class RoomImageViewSet(viewsets.ModelViewSet):
    queryset = RoomImage.objects.all()
    serializer_class = RoomImageSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly,]

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return Booking.objects.all()
        return Booking.objects.filter(user=user)



class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [CheckAuthorReview, CheckRole]



class FavoriteViewSet(viewsets.ModelViewSet):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [permissions.IsAuthenticated]


class FavoriteItemViewSet(viewsets.ModelViewSet):
    queryset = FavoriteItem.objects.all()
    serializer_class = FavoriteItemSerializer
    permission_classes = (permissions.IsAuthenticated,)


class AmenitiesViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Amenities.objects.all()
    serializer_class = AmenitiesSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class RoomViewViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = RoomView.objects.all()
    serializer_class = RoomViewSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class BathroomFeatureViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = BathroomFeature.objects.all()
    serializer_class = BathroomFeatureSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]

class OwnerOnlyAPIView(generics.CreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]

class HotelCreateAPIView(generics.CreateAPIView):
    queryset = Hotel.objects.all()
    serializer_class = HotelCreateSerializer
    permission_classes = [IsOwnerOrReadOnly ]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class BookingCreateAPIView(generics.CreateAPIView):

    serializer_class = BookingSerializer
    permission_classes = [CheckRole, CheckAuthorReview]

class BookingCancelAPIView(generics.UpdateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [CheckRole, CheckAuthorReview
                          ]
    def patch(self, request, *args, **kwargs):
        booking = self.get_object()
        if booking.user != request.user:
                return Response({'detail': "Нельзя отменить чужое бронирование."}, status=status.HTTP_403_FORBIDDEN)
        booking.is_active = False
        booking.save()
        return Response({"detail": "Бронирование отменено."}, status=status.HTTP_200_OK)


