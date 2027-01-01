"""
URL configuration for catuc_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.contrib import admin
from django.urls import path

from core.views import (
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
path('admin/', admin.site.urls),

path('api/sdg-goals/', SDGGoalListCreateView.as_view(), name='sdg-goals'),
path('api/projects/', ProjectListCreateView.as_view(), name='projects'),
path('api/activities/', ActivityListCreateView.as_view(), name='activities'),
path('api/membership-applications/', MembershipApplicationListCreateView.as_view(), name='membership-applications'),
path('api/members/', MemberListCreateView.as_view(), name='members'),
path('api/activity-participants/', ActivityParticipantListCreateView.as_view(), name='activity-participants'),
path('api/contact-messages/', ContactMessageListCreateView.as_view(), name='contact-messages'),
path('api/gallery-images/', GalleryImageListCreateView.as_view(), name='gallery-images'),

]
