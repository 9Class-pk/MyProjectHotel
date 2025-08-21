from rest_framework.fields import SerializerMethodField
from .models import (
    Country, City, Service, UserProfile, Hotel, HotelImage, Room, RoomImage,
    Booking, Review, Favorite, FavoriteItem, Amenities, BathroomFeature, RoomView
)
from rest_framework import serializers, permissions
from django.db.models import Avg,Count, Sum
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth import get_user_model
User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)
    role = serializers.ChoiceField(choices=UserProfile.ROLE_CHOICES, default='client')
    class Meta:
        model = UserProfile
        fields = ('username','email', 'password', 'password2', 'role')

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают."})
        return attrs

    def create(self, validated_data):
        password = validated_data.pop('password')
        validated_data.pop('password2')
        user = UserProfile.objects.create_user(**validated_data)
        user.set_password(password)
        user.save()
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'id': instance.id,
                'username': instance.username,
                'email': instance.email,
                'role': instance.role,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class CitySerializer(serializers.ModelSerializer):
    class Meta:
        model = City
        fields = ['id', 'city_name']


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields =  ['id', 'service_image', 'service_name']


class AmenitiesSerializer(serializers.ModelSerializer):
    class Meta:
        model = Amenities
        fields = ['id', 'name', 'icon']

class RoomViewSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomView
        fields = ['id', 'name']

class BathroomFeatureSerializer(serializers.ModelSerializer):
    class Meta:
        model = BathroomFeature
        fields = ['id', 'name']



class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'username', 'first_name', 'last_name', 'role']


class RoomImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = RoomImage
        fields = ['room', 'room_image']


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class RoomListSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = ['id',
              'hotel',
              'room_number',
              'room_type',
              'room_status',
              'price',
              'room_images',
              'max_guests',
              ]


class RoomDetailSerializer(serializers.ModelSerializer):
    room_images = RoomImageSerializer(many=True, read_only=True)
    service = ServiceSerializer(many=True, read_only=True)
    service_images = ServiceSerializer(many=True, read_only=True)
    bathroom_features = BathroomFeatureSerializer(many=True, read_only=True)
    views = RoomViewSerializer(many=True, read_only=True)
    amenities =AmenitiesSerializer(many=True, read_only=True)

    class Meta:
        model = Room
        fields = [
            'hotel',
            'room_images',
            'room_description',
            'room_type',
            'room_number',
            'room_status',
            'price',
            'amenities',
            'service',
            'service_images',
            'bathroom_features',
            'views',
            'square_meters','bed_type',
            'non_smoking',
            'rating_beds', ]

    def get_room_images(self, obj):
        return [image.room_image.url for image in obj.room_images.all()]


class HotelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = HotelImage
        fields = ['hotel_image']


class HotelListSerializer(serializers.ModelSerializer):
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    country = CountrySerializer(read_only=True)
    city = CitySerializer(read_only=True)
    class Meta:
        model = Hotel
        fields = ['id', 'hotel_name', 'hotel_stars', 'description',  'country',
                  'city', 'hotel_images',]


class HotelDetailSerializer(serializers.ModelSerializer):
    country = CountrySerializer(read_only=True)
    city = CitySerializer(read_only=True)
    hotel_images = HotelImageSerializer(many=True, read_only=True)
    rooms = RoomDetailSerializer(many=True, read_only=True)
    service = ServiceSerializer(many=True, read_only=True)
    service_images = ServiceSerializer(many=True, read_only=True)
    owner = OwnerSerializer(read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    reviews_people = serializers.SerializerMethodField()



    class Meta:
        model = Hotel
        fields = ['hotel_name', 'hotel_images', 'hotel_stars', 'country',
                  'city', 'street', 'rooms',
                  'postal_index', 'service', 'service_images', 'description',
                  'owner', 'reviews', 'average_rating', 'reviews_people',]

    def get_average_rating(self, obj):
        avg = obj.reviews.aggregate(average=Avg('stars'))['average']
        return round(avg, 2) if avg else None

    def get_reviews_people(self, obj):
        count = obj.reviews.aggregate(people=Count('id'))['people']
        return count


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ["id", "room", "check_in", "check_out", "status", "payment_status"]



class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


class FavoriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'



class HotelCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hotel
        fields = ['hotel_name', 'street', 'postal_index', 'description', 'country', 'city', 'owner',
                  'hotel_images', 'hotel_stars']