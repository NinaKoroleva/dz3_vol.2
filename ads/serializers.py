from rest_framework import serializers
from .models import Ad, Category

MAX_ACTIVE_ADS = 10

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ('id', 'name')

class AdSerializer(serializers.ModelSerializer):
    author = serializers.ReadOnlyField(source='author.username')
    category = CategorySerializer(read_only=True)
    category_id = serializers.PrimaryKeyRelatedField(
        queryset=Category.objects.all(),
        source='category',
        write_only=True,
        required=False,
    )

    class Meta:
        model = Ad
        fields = (
            'id','title','description','price','author','category','category_id','created_at','updated_at',
        )
        read_only_fields = ('id','author','created_at','updated_at')

    def validate(self, attrs):
        request = self.context.get('request')
        if request and request.method == 'POST':
            user = request.user
            if Ad.objects.filter(author=user).count() >= MAX_ACTIVE_ADS:
                raise serializers.ValidationError(
                    f'У вас уже {MAX_ACTIVE_ADS} активных объявлений. Удалите старые, чтобы добавить новые.'
                )
        return attrs

    def validate_price(self, value):
        if value < 0:
            raise serializers.ValidationError('Цена не может быть отрицательной.')
        return value

    def validate_title(self, value):
        if not value or len(value.strip()) < 3:
            raise serializers.ValidationError('Заголовок слишком короткий.')
        return value
