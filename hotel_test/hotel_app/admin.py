from django.contrib import admin
from .models import (Hotel, HotelImage, City, Room, RoomImage, Service, Review,
                     Booking, Favorite, FavoriteItem, Country, \
                     UserProfile, Amenities, RoomView, BathroomFeature)
from modeltranslation.admin import TranslationAdmin, TranslationInlineModelAdmin
from django import forms

admin.site.register(UserProfile)
admin.site.register(Review)
admin.site.register(Favorite)
admin.site.register(FavoriteItem)


class BaseTranslationAdmin(TranslationAdmin):
    class Media:
        js = (
            'http://ajax.googleapis.com/ajax/libs/jquery/1.9.1/jquery.min.js',
            'http://ajax.googleapis.com/ajax/libs/jqueryui/1.10.2/jquery-ui.min.js',
            'modeltranslation/js/tabbed_translation_fields.js',
        )
        css = {
            'screen': ('modeltranslation/css/tabbed_translation_fields.css',),
        }



@admin.register(Country, City, Service, Amenities, RoomView, BathroomFeature)
class ProductAdmin(BaseTranslationAdmin):
    pass


class HotelImageInLine(admin.TabularInline):
    model = HotelImage
    extra = 1


@admin.register(Hotel)
class HotelAdmin(BaseTranslationAdmin):
    inlines = [HotelImageInLine]

class RoomImageInLine(admin.TabularInline):
    model = RoomImage
    extra = 1

@admin.register(Room)
class RoomAdmin(BaseTranslationAdmin):
    inlines = [RoomImageInLine]


class BookingAdminForm(forms.ModelForm):
    room = forms.ModelChoiceField(
        queryset=Room.objects.all(),
        label="Room",
        empty_label="Rooms",
        to_field_name='room_number'
    )

    class Meta:
        model = Booking
        fields = '__all__'

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    form = BookingAdminForm



