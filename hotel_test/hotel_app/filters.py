from dataclasses import field

import django_filters
from .models import Hotel, Room, Amenities


class HotelFilter(django_filters.FilterSet):
    country = django_filters.NumberFilter(field_name='country__id')
    city = django_filters.NumberFilter(field_name='city__id')
    hotel_stars = django_filters.NumberFilter(field_name='hotel_stars')
    price_min = django_filters.NumberFilter(field_name='rooms__price', lookup_expr='gte')
    price_max = django_filters.NumberFilter(field_name='rooms__price', lookup_expr='lte')




    class Meta:
        model = Hotel
        fields = ['country', 'city', 'hotel_stars', 'price_min', 'price_max',]


class RoomFilter(django_filters.FilterSet):
    min_price = django_filters.NumberFilter(field_name='price', lookup_expr='gte')
    max_price = django_filters.NumberFilter(field_name='price', lookup_expr='lte')
    room_type = django_filters.ChoiceFilter(field_name='room_type', choices=Room.TYPE_CHOICES)
    room_status = django_filters.ChoiceFilter(field_name='room_status', choices=Room.STATUS_CHOICES)
    room_number = django_filters.NumberFilter(field_name='room_number')
    hotel = django_filters.NumberFilter(field_name='hotel__id')
    max_guests = django_filters.NumberFilter(field_name='max_guests', lookup_expr='gte')

    class Meta:
        model = Room
        fields = ['min_price', 'max_price', 'room_type', 'room_status', 'room_number', 'hotel', 'max_guests']