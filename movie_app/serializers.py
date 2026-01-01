from rest_framework import serializers
from .models import Movie, Category, Country, Director, Actor, MovieFrame, MovieVideo, Genre, Review, Rating, Favorite, \
    FavoriteItem, UserProfile
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate


class UserRegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ('username', 'email', 'password',
                  'age', 'phone_number', 'date_registered')
        extra_kwargs = {'password': {'write_only': True}}

    def create(self, validated_data):
        user = UserProfile.objects.create_user(**validated_data)
        return user

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class UserLoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(**data)
        if user and user.is_active:
            return user
        raise serializers.ValidationError("Неверные учетные данные")

    def to_representation(self, instance):
        refresh = RefreshToken.for_user(instance)
        return {
            'user': {
                'username': instance.username,
                'email': instance.email,
            },
            'access': str(refresh.access_token),
            'refresh': str(refresh),
        }


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'category_name']


class GenreNameSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['genre_name']


class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'genre_name']


class CategoryDetailSerializer(serializers.ModelSerializer):
    genre = GenreNameSerializer(many=True, read_only=True)

    class Meta:
        model = Category
        fields = ['category_name', 'genre']


class CountrySerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['country_name']


class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ['id', 'country_name']


class CountryDetailSerializer(serializers.ModelSerializer):
    country_movies = MovieSerializer(many=True, read_only=True, source='movie_set')

    class Meta:
        model = Country
        fields = ['country_name', 'country_movies']


class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['id', 'full_name']


class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ['full_name']


class MovieListSerializer(serializers.ModelSerializer):
    country = CountrySerializer(many=True, read_only=True)

    class Meta:
        model = Movie
        fields = ['id', 'movie_poster', 'movie_name', 'year', 'country']


class DirectorDetailSerializer(serializers.ModelSerializer):
    birth_date = serializers.DateField(format='%d/%m/%Y')
    director_movies = MovieListSerializer(many=True, read_only=True, source='movie_set')

    class Meta:
        model = Director
        fields = ['full_name', 'director_photo', 'birth_date', 'bio', 'director_movies']


class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['id', 'full_name']


class ActorDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ['full_name']


class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'


class MovieVideoSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieVideo
        fields = '__all__'


class UserProfileReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['id', 'user_photo', 'username']


class UserProfileDetailSerializer(serializers.ModelSerializer):
    date_registered = serializers.DateTimeField(format='%d/%m/%Y %H:%M')

    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'username', 'user_photo', 'email', 'age',
                  'status', 'date_registered']


class ReviewCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = '__all__'


class ReviewSerializer(serializers.ModelSerializer):
    created_date = serializers.DateTimeField(format='%d-%m-%Y %H:%M')
    user = UserProfileReviewSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ['user', 'comment', 'parent', 'created_date']


class RatingCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating
        fields = ['user', 'stars']


class UserProfileRatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name']


class RatingSerializer(serializers.ModelSerializer):
    user = UserProfileRatingSerializer(read_only=True)

    class Meta:
        model = Rating
        fields = ['user', 'stars']


class FavoriteItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = FavoriteItem
        fields = '__all__'


class FavoriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Favorite
        fields = '__all__'


# ИСПРАВЛЕНО: было fields = 'image', должно быть fields = ['image']
class MovieFrameSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieFrame
        fields = ['image']


class GenreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ['id', 'genre_name']


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = '__all__'


class MovieDetailSerializer(serializers.ModelSerializer):
    year = serializers.DateField(format='%d-%m-%Y')
    country = CountrySerializer(many=True, read_only=True)
    director = DirectorSerializer(many=True, read_only=True)
    Genre = GenreNameSerializer(many=True, read_only=True)
    actors = ActorSerializer(many=True, read_only=True)
    videos = MovieVideoSerializer(many=True, read_only=True)
    frames = MovieFrameSerializer(many=True, read_only=True)
    ratings = RatingSerializer(many=True, read_only=True)
    reviews = ReviewSerializer(many=True, read_only=True)
    avg_detail = serializers.SerializerMethodField()
    get_count_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ['movie_name', 'year', 'country', 'Genre', 'director', 'movie_type',
                  'movie_time', 'actors', 'movie_poster', 'trailer', 'description',
                  'movie_status', 'videos', 'frames', 'ratings', 'reviews',
                  'avg_detail', 'get_count_rating']

    def get_avg_detail(self, obj):
        return obj.get_avg_rating()

    def get_count_rating(self, obj):
        return obj.get_count_rating()


class GenreDetailSerializer(serializers.ModelSerializer):
    movies = MovieListSerializer(many=True, read_only=True, source='movie_set')

    class Meta:
        model = Genre
        fields = ['id', 'genre_name', 'movies']