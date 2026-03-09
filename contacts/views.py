from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .serializers import IdentifySerializer
from .services import reconcile_identity


@api_view(['POST'])
def identify(request):

    serializer = IdentifySerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    email = serializer.validated_data.get('email')
    phone = serializer.validated_data.get('phoneNumber')

    result = reconcile_identity(email, phone)

    return Response({
        "contact": result
    })