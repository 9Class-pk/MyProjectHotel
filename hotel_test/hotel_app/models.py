from django.contrib.auth.models import AbstractUser
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from phonenumber_field.modelfields import PhoneNumberField


class Country(models.Model):
    country_name = models.CharField(max_length=16, unique=True, db_index=True)
    country_image = models.ImageField(upload_to='country_images/')

    def __str__(self):
        return self.country_name


class UserProfile(AbstractUser):
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True,db_index=True)
    user_image = models.ImageField(upload_to='user_images/', null=True, blank=True)
    age = models.PositiveSmallIntegerField(validators=[MinValueValidator(18),
                                                       MaxValueValidator(70)],
                                           null=True, blank=True)
    phone_number = PhoneNumberField(blank=True, null=True)
    ROLE_CHOICES = (
    ('client', 'client'),
    ('owner', 'owner')
    )
    role = models.CharField(max_length=32, choices=ROLE_CHOICES, default='client')
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.first_name}, {self.last_name}, {self.role}'


class City(models.Model):
    city_image = models.ImageField(upload_to='city_images')
    city_name = models.CharField(max_length=16, db_index=True)

    def __str__(self):
        return self.city_name


class Service(models.Model):
    service_image = models.ImageField(upload_to='service_images')
    service_name = models.CharField(max_length=32)

    def __str__(self):
        return self.service_name


class Amenities(models.Model):
    name = models.CharField(max_length=64)
    icon = models.ImageField(upload_to='amenities_image', null=True, blank=True)

    def __str__(self):
        return self.name


class RoomView(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name


class BathroomFeature(models.Model):
    name = models.CharField(max_length=64)

    def __str__(self):
        return self.name


class Hotel(models.Model):
    hotel_name = models.CharField(max_length=64)
    country = models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True, db_index=True)
    city = models.ForeignKey(City, on_delete=models.CASCADE, null=True, db_index=True)
    hotel_stars = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)], null=True, blank=True)
    street = models.CharField(max_length=100)
    postal_index = models.PositiveSmallIntegerField()
    description = models.TextField()
    service = models.ManyToManyField(Service)
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)


    def __str__(self):
        return self.hotel_name


class HotelImage(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,related_name='hotel_images')
    hotel_image = models.ImageField(upload_to='hotel_images/')

    def __str__(self):
        return f'{self.hotel}, {self.hotel_image}'


class Room(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE, related_name='rooms')
    room_number = models.IntegerField()
    TYPE_CHOICES = (
    ('люкс','люкс'),
    ('полулюкс','полулюкс'),
    ('семейный','семейный'),
    ('одноместный','одноместный'),
    )
    room_type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    
    STATUS_CHOICES = (
    ('свободен','свободен'),
    ('бронирован', 'бронирован'),
    ('занят', 'занят'),
    )
    room_status = models.CharField(max_length=24, choices=STATUS_CHOICES, default='свободен')
    room_description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    max_guests = models.PositiveSmallIntegerField(default=2)
    amenities = models.ManyToManyField(Amenities, blank=True)
    square_meters = models.PositiveSmallIntegerField(default=27)
    bed_type = models.CharField(max_length=64, default='1 одна большая двуспальная кровать')
    non_smoking = models.BooleanField(default=True)
    views = models.ManyToManyField(RoomView, blank=True)
    rating_beds = models.DecimalField(max_digits=3, decimal_places=1, blank=True, null=True)
    service = models.ManyToManyField(Service)
    bathroom_features = models.ManyToManyField(BathroomFeature, blank=True)

    def __str__(self):
        return  f'{self.hotel}, {self.room_number},{self.price}, {self.room_type}'

    class Meta:
        ordering = ['room_number']
        unique_together = ('hotel', 'room_number')


class RoomImage(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='room_images')
    room_image = models.ImageField(upload_to='room_images')

    def __str__(self):
        return f'{self.room}, {self.room_image}'


class RoomAvailability(models.Model):
    room = models.ForeignKey(Room, on_delete=models.CASCADE, related_name='availability')
    date = models.DateField()
    is_available = models.BooleanField(default=True)

    class Meta:
        unique_together = ('room', 'date')


class Booking(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    check_in = models.DateField()
    check_out = models.DateField()
    STATUS_CHOICES = (
    ('ожидает', 'ожидает'),
    ('подтверждена', 'подтверждена'),
    ('отменена', 'отменена'),
    ('завершена', 'завершена')

    )
    status = models.CharField(max_length=24, choices=STATUS_CHOICES,
                              default='ожидает')
    payment_status = models.CharField(max_length=32,
                                      choices=(('оплачен','оплачен'),('ожидает','ожидает')),
                                      default='ожидает')


    def __str__(self):
        return f'{self.hotel}, {self.user}'


class Review(models.Model):
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE,  related_name='reviews')
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    comment = models.TextField()
    stars = models.PositiveSmallIntegerField(choices=[(i, str(i))for i in range(1, 11)])

    def __str__(self):
        return f'{self.hotel}, {self.user}, {self.stars}'



class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.user}'


class FavoriteItem(models.Model):
    favorite = models.ForeignKey(Favorite, on_delete=models.CASCADE)
    hotel = models.ForeignKey(Hotel, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.favorite}, {self.hotel}'




