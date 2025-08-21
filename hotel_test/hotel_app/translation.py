from modeltranslation.translator import TranslationOptions,register
from .models import Hotel, Country, City, Service, Room, Amenities, RoomView, BathroomFeature


@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)

@register(City)
class CityTranslationOptions(TranslationOptions):
    fields = ('city_name',)

@register(Service)
class ServiceTranslationOptions(TranslationOptions):
    fields = ('service_name',)

@register(Hotel)
class HotelTranslationOptions(TranslationOptions):
    fields = ('hotel_name', 'street', 'description',)

@register(Room)
class RoomTranslationOptions(TranslationOptions):
    fields = ('room_description',)

@register(Amenities)
class AmenitiesTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(RoomView)
class RoomReviewTranslationOptions(TranslationOptions):
    fields = ('name',)

@register(BathroomFeature)
class BathroomFeatureTranslationOptions(TranslationOptions):
    fields = ('name',)