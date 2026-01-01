from django.db import models
from django.contrib.auth.models import AbstractUser
from phonenumber_field.modelfields import PhoneNumberField
from django.core.validators import MinValueValidator, MaxValueValidator
from django.db.models import ForeignKey

StatusChoices = (
        ('pro', 'pro'),
        ('simple', 'simple'),
    )

class UserProfile(AbstractUser):
    phone_number = PhoneNumberField(null=True, blank=True)
    age = models.IntegerField(validators=[MinValueValidator(10), MaxValueValidator(70)],
                              null=True, blank=True)
    user_photo = models.ImageField(upload_to='user_images', null=True, blank=True)
    status = models.CharField(max_length=10, choices=StatusChoices, default='simple')
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name}, {self.last_name}"

class Category(models.Model):
    category_name = models.CharField(max_length=20, unique=True)
    def __str__(self):
        return self.category_name



class Genre(models.Model):
    genre_name = models.CharField(max_length=30)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='genre')
    def __str__(self):
        return self.genre_name



class Country(models.Model):
    country_name = models.CharField(max_length=30, unique=True)
    def __str__(self):
        return self.country_name

class Director(models.Model):
    full_name = models.CharField(max_length=100, verbose_name='ФИО')
    director_photo = models.ImageField(upload_to='director_images', null=True, blank=True)
    birth_date = models.DateField()
    bio = models.TextField()
    def __str__(self):
         return self.full_name



class Actor(models.Model):
    full_name = models.CharField(max_length=100, verbose_name='ФИО')
    director_photo = models.ImageField(upload_to='actor_images', null=True, blank=True)
    birth_date = models.DateField()
    bio = models.TextField()

    def __str__(self):
        return self.full_name


class Movie(models.Model):
    movie_name = models.CharField(max_length=100)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name='country_movies')
    director = models.ManyToManyField(Director, related_name='director_movies')
    Genre = models.ManyToManyField(Genre, related_name='movies')
    MovieChoices = (
        ('360p', '360p'),
        ('480p', '480p'),
        ('720p', '720p'),
        ('1080p', '1080p'),
        ('1080p ultra', '1080p ultra'),
    )
    movie_type = models.CharField(max_length=20, choices=MovieChoices)
    movie_time = models.PositiveSmallIntegerField()
    actors = models.ManyToManyField(Actor)
    movie_poster = models.ImageField(upload_to='posters', null=True, blank=True)
    trailer = models.URLField(null=True, blank=True)
    description = models.TextField()
    movie_status = models.CharField(max_length=10, choices=StatusChoices, default='simple')
    def __str__(self):
        return self.movie_name

    def get_avg_rating(self):
        all_ratings = self.ratings.all()
        if all_ratings.exists():
            return round(sum([i.stars for i in all_ratings]) / all_ratings.count(), 2)
        return 0

    def get_count_rating(self):
        return self.ratings.count()

class MovieVideo(models.Model):
    video_name = models.CharField(max_length=100)
    video = models.FileField(upload_to='video_files', null=True, blank=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='videos')

    def __str__(self):
        return self.video_name


class MovieFrame(models.Model):
    image = models.ImageField(upload_to='movie_frames', null=True, blank=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='frames')

    def __str__(self):
        return f' {self.movie}, {self.image}'

class Rating(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='ratings')
    stars = models.PositiveIntegerField(choices= [(i, str(i))  for i in range(1, 11)])
    # created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f' {self.user}, {self.movie}, {self.stars}'


class Review(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE, related_name='reviews')
    parent = models.ForeignKey('self', on_delete=models.CASCADE, null=True, blank=True)
    comment = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f' {self.user}, {self.comment}'

class Favorite(models.Model):
    user = models.OneToOneField(UserProfile, on_delete=models.CASCADE)

    def __str__(self):
        return  f'{self.user}'

class FavoriteItem(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)

class History(models.Model):
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f' {self.user}, {self.movie}, {self.created_date}'

