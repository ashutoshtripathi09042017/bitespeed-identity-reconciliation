from rest_framework import serializers

class IdentifySerializer(serializers.Serializer):

    email = serializers.EmailField(required=False, allow_null=True)
    phoneNumber = serializers.CharField(required=False, allow_null=True)