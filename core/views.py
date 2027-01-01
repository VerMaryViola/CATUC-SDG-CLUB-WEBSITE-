from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAdminUser

from .models import (
SDGGoal,
Project,
Activity,
MembershipApplication,
Member,
ActivityParticipant,
ContactMessage,
GalleryImage
)

from .serializers import (
SDGGoalSerializer,
ProjectSerializer,
ActivitySerializer,
MembershipApplicationSerializer,
MemberSerializer,
ActivityParticipantSerializer,
ContactMessageSerializer,
GalleryImageSerializer
)

#Public information

class SDGGoalListCreateView(generics.ListCreateAPIView):
 queryset = SDGGoal.objects.all()
serializer_class = SDGGoalSerializer
permission_classes = [AllowAny]
http_method_names = ['get', 'head', 'options']

class ProjectListCreateView(generics.ListCreateAPIView):
 queryset = Project.objects.all()
serializer_class = ProjectSerializer
permission_classes = [AllowAny]
http_method_names = ['get', 'head', 'options']

class ActivityListCreateView(generics.ListCreateAPIView):
 queryset = Activity.objects.all()
serializer_class = ActivitySerializer
permission_classes = [AllowAny]
http_method_names = ['get', 'head', 'options']

class GalleryImageListCreateView(generics.ListCreateAPIView):
 queryset = GalleryImage.objects.all()
serializer_class = GalleryImageSerializer
permission_classes = [AllowAny]
http_method_names = ['get', 'head', 'options']

#Membership applications

class MembershipApplicationListCreateView(generics.ListCreateAPIView):
 queryset = MembershipApplication.objects.all()
serializer_class = MembershipApplicationSerializer
permission_classes = [AllowAny]
http_method_names = ['post', 'head', 'options']

#Contact messages

class ContactMessageListCreateView(generics.ListCreateAPIView):
 queryset = ContactMessage.objects.all()
serializer_class = ContactMessageSerializer
permission_classes = [AllowAny]
http_method_names = ['post', 'head', 'options']

#Admin-only records

class MemberListCreateView(generics.ListCreateAPIView):
 queryset = Member.objects.all()
serializer_class = MemberSerializer
permission_classes = [IsAdminUser]

class ActivityParticipantListCreateView(generics.ListCreateAPIView):
 queryset = ActivityParticipant.objects.all()
serializer_class = ActivityParticipantSerializer
permission_classes = [IsAdminUser]