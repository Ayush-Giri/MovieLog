from rest_framework import serializers
from custom_user.models import CustomUserModel


class CustomUserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    # this confirm password is not in model fields so we have to send mention it here explicitly and its also write only  same with password
    # it is model field and it is write only
    confirm_password = serializers.CharField(write_only=True) 
    class Meta:
        model = CustomUserModel
        fields = [
            'username',
            'first_name',
            'last_name',
            'email',
            'password',
            'confirm_password',
            'profile_image'
        ]
    
    def validate(self, data):
        if data['password'] != data['confirm_password']:
            raise serializers.ValidationError("passwords do not match")
        return data


    def create(self, validated_data):
        # here we are removing the field form the data dict i.e confirm_password field
        validated_data.pop('confirm_password')
        return CustomUserModel.objects.create_user(**validated_data)
    



