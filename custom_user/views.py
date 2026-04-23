from django.shortcuts import render
from rest_framework.viewsets import GenericViewSet
from rest_framework.mixins import CreateModelMixin, UpdateModelMixin, RetrieveModelMixin
from custom_user.models import CustomUserModel
from custom_user.serializers import CustomUserSerializer
from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

# Create your views here.

class CustomUserViewSet(CreateModelMixin, UpdateModelMixin, GenericViewSet):
    queryset = CustomUserModel.objects.all()
    serializer_class = CustomUserSerializer


class UserProfileRetrieveView(RetrieveAPIView):
    serializer_class = CustomUserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        # since i only need the single instance so use get object i dont need a queryset
        return self.request.user

    # def get_queryset(self):
    #     queryset = CustomUserModel.objects.filter(username=self.request.user.username)



class ChangePassword(APIView):
    permission_classes = [IsAuthenticated]
    def patch(self, request):
        raw_password = request.data.get('password')
        new_password = request.data.get('new_password')
        user = request.user

        if user.check_password(raw_password):
            user.set_password(new_password)
            user.save()
            return Response(
                {"message": "password updated succesfully"},
                status=status.HTTP_200_OK
            )
        else:
            return Response(
                {"message": "sorry the password does not match"},
                status=status.HTTP_400_BAD_REQUEST
            )





