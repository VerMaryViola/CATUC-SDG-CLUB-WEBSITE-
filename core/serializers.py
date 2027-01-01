from rest_framework import serializers
from .models import(
    SDGGoal,
    Project,
    Activity,
    MembershipApplication,
    Member,
    ActivityParticipant,
    ContactMessage,
    GalleryImage
)

class SDGGoalSerializer(serializers.ModelSerializer):
    class Meta:
        model=SDGGoal
        fields= '__all__'  

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'
        
class ActivitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Activity
        fields = '__all__'      
        
class MembershipApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipApplication
        fields = '__all__'          

class MemberSerializer(serializers.ModelSerializer):
    class Meta:
        model=Member
        fields = '__all__'

class ActivityParticipantSerializer(serializers.ModelSerializer):
    class Meta:
        model = ActivityParticipant
        fields = '__all__'

class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = '__all__'        

class GalleryImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = GalleryImage
        fields = '__all__'        