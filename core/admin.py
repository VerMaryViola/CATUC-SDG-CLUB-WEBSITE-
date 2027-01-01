from django.contrib import admin
from .models import (
    Activity,
    SDGGoal,
    Project,
    MembershipApplication,
    Member,
    ActivityParticipant,
    ContactMessage,
    GalleryImage
)

admin.site.register(Activity)
admin.site.register(SDGGoal)
admin.site.register(Project)
admin.site.register(MembershipApplication)
admin.site.register(Member)
admin.site.register(ActivityParticipant)
admin.site.register(ContactMessage)
admin.site.register(GalleryImage)