from rest_framework import serializers
from .models import Teacher, NonTeaching

class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'

class NonTeachingSerializer(serializers.ModelSerializer):
    class Meta:
        model = NonTeaching
        fields = '__all__'
