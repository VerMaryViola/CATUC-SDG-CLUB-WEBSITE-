from django.urls import path

from django.urls import path

from .views import (
SDGGoalListCreateView,
ProjectListCreateView,
ActivityListCreateView,
MembershipApplicationListCreateView,
MemberListCreateView,
ActivityParticipantListCreateView,
ContactMessageListCreateView,
GalleryImageListCreateView
)

urlpatterns = [
path('sdg-goals/', SDGGoalListCreateView.as_view(), name='sdg-goals'),

path('projects/', ProjectListCreateView.as_view(), name='projects'),

path('activities/', ActivityListCreateView.as_view(), name='activities'),

path('membership-applications/', MembershipApplicationListCreateView.as_view(), name='membership-applications'),

path('members/', MemberListCreateView.as_view(), name='members'),

path('activity-participants/', ActivityParticipantListCreateView.as_view(), name='activity-participants'),

path('contact-messages/', ContactMessageListCreateView.as_view(), name='contact-messages'),

path('gallery-images/', GalleryImageListCreateView.as_view(), name='gallery-images'),

]