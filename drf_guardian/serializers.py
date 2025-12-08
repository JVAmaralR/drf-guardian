from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from drf_guardian import settings as guardian_settings

User = get_user_model()


class RegisterSerializer(serializers.Serializer):
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        style={'input_type': 'password'}
    )
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        login_field = guardian_settings.LOGIN_FIELD
        password_field = guardian_settings.PASSWORD_FIELD
        
        self.fields[login_field] = serializers.CharField(required=True)
        self.fields[password_field] = serializers.CharField(
            write_only=True,
            required=True,
            style={'input_type': 'password'}
        )
    
    def validate(self, attrs):
        login_field = guardian_settings.LOGIN_FIELD
        password_field = guardian_settings.PASSWORD_FIELD
        
        login_value = attrs.get(login_field)
        password = attrs.get(password_field)
        password_confirm = attrs.get('password_confirm')
        
        if not login_value:
            raise serializers.ValidationError({
                login_field: f"This field is required."
            })
        
        filter_kwargs = {f"{login_field}__iexact": login_value}
        if User.objects.filter(**filter_kwargs).exists():
            raise serializers.ValidationError({
                login_field: f"A user with this {login_field} already exists."
            })
        
        if password != password_confirm:
            raise serializers.ValidationError({
                'password_confirm': 'Passwords do not match.'
            })
        
        min_length = guardian_settings.MIN_PASSWORD_LENGTH
        if len(password) < min_length:
            raise serializers.ValidationError({
                password_field: f'Password must be at least {min_length} characters.'
            })
        
        try:
            validate_password(password)
        except ValidationError as e:
            raise serializers.ValidationError({
                password_field: list(e.messages)
            })
        
        return attrs
    
    def create(self, validated_data):
        password_field = guardian_settings.PASSWORD_FIELD
        login_field = guardian_settings.LOGIN_FIELD
        
        validated_data.pop('password_confirm')
        password = validated_data.pop(password_field)
        login_value = validated_data.pop(login_field)
        
        user_data = {login_field: login_value}
        user_data.update(validated_data)
        
        user = User(**user_data)
        user.set_password(password)
        user.save()
        
        return user
    
    def to_representation(self, instance):
        login_field = guardian_settings.LOGIN_FIELD
        return {
            'id': instance.pk,
            login_field: getattr(instance, login_field)
        }