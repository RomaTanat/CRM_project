from rest_framework import serializers
from .models import ParentStudentLink

class ParentStudentLinkSerializer(serializers.ModelSerializer):
    class Meta:
        model = ParentStudentLink
        fields = '__all__'
